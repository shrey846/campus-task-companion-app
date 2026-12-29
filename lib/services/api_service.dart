import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/task.dart';

class TaskApiService {
  final String baseUrl;

  const TaskApiService({this.baseUrl = 'http://10.0.2.2:8000'});

  Future<List<CampusTask>> fetchTasks() async {
    final res = await http.get(Uri.parse('$baseUrl/tasks'));
    if (res.statusCode != 200) {
      throw Exception('Failed to load tasks (${res.statusCode})');
    }
    final List<dynamic> data = jsonDecode(res.body) as List<dynamic>;
    return data.map((e) => CampusTask.fromJson(e as Map<String, dynamic>)).toList();
  }

  Future<CampusTask> createTask({
    required String title,
    required String course,
    required String dueDate,
    String priority = 'Medium',
  }) async {
    final res = await http.post(
      Uri.parse('$baseUrl/tasks'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({
        'title': title,
        'course': course,
        'due_date': dueDate,
        'priority': priority,
      }),
    );
    if (res.statusCode != 201 && res.statusCode != 200) {
      throw Exception('Failed to create task (${res.statusCode})');
    }
    return CampusTask.fromJson(jsonDecode(res.body) as Map<String, dynamic>);
  }
}
