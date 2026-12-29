class CampusTask {
  final int id;
  final String title;
  final String course;
  final String dueDate;
  final String priority;
  final bool isCompleted;

  const CampusTask({
    required this.id,
    required this.title,
    required this.course,
    required this.dueDate,
    required this.priority,
    required this.isCompleted,
  });

  factory CampusTask.fromJson(Map<String, dynamic> json) {
    return CampusTask(
      id: json['id'] as int,
      title: json['title'] as String,
      course: json['course'] as String,
      dueDate: json['due_date'] as String,
      priority: json['priority'] as String,
      isCompleted: (json['is_completed'] == true || json['is_completed'] == 1),
    );
  }
}
