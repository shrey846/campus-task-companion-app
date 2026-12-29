import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../models/task.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  static const _platform = MethodChannel('com.shrey.campustask/device');
  String _platformStatus = 'Android Kotlin Bridge Ready';

  final List<CampusTask> _tasks = [
    const CampusTask(
      id: 1,
      title: 'DBMS Normalization Lab Report',
      course: 'Database Systems',
      dueDate: '2027-01-12',
      priority: 'High',
      isCompleted: false,
    ),
    const CampusTask(
      id: 2,
      title: 'React JS Portfolio Components',
      course: 'Web Engineering',
      dueDate: '2027-01-15',
      priority: 'Medium',
      isCompleted: true,
    ),
  ];

  @override
  void initState() {
    super.initState();
    _checkNativeBridge();
  }

  Future<void> _checkNativeBridge() async {
    try {
      final info = await _platform.invokeMethod<String>('getDeviceInfo');
      if (info != null && mounted) {
        setState(() => _platformStatus = info);
      }
    } on PlatformException {
      // Fallback safely when running on non-Android targets
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Campus Task Companion')),
      body: Column(
        children: [
          Container(
            width: double.infinity,
            padding: const EdgeInsets.all(12),
            color: Theme.of(context).colorScheme.surfaceContainerHighest,
            child: Text(_platformStatus, style: const TextStyle(fontSize: 12)),
          ),
          Expanded(
            child: ListView.builder(
              itemCount: _tasks.length,
              itemBuilder: (context, index) {
                final t = _tasks[index];
                return ListTile(
                  leading: Icon(
                    t.isCompleted ? Icons.check_circle : Icons.radio_button_unchecked,
                    color: t.isCompleted ? Colors.green : Colors.blueGrey,
                  ),
                  title: Text(t.title),
                  subtitle: Text('${t.course} · Due ${t.dueDate}'),
                  trailing: Chip(label: Text(t.priority)),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
