import React, { useState, useEffect } from 'react'
import { useAuth } from '../context/AuthContext'
import { Calendar, CheckSquare, DollarSign, User, Clock, TrendingUp } from 'lucide-react'
import { attendanceAPI, tasksAPI, salaryAPI } from '../utils/api'

const Dashboard = () => {
  const { user } = useAuth()
  const [stats, setStats] = useState({
    attendance: 0,
    tasks: 0,
    salary: 0,
    leaves: 0
  })
  const [recentActivity, setRecentActivity] = useState([])

  useEffect(() => {
    fetchDashboardData()
  }, [])

  const fetchDashboardData = async () => {
    try {
      // Fetch recent attendance
      const attendanceResponse = await attendanceAPI.getMyAttendance()
      const attendanceData = attendanceResponse.data

      // Fetch tasks
      const tasksResponse = await tasksAPI.getMyTasks()
      const tasksData = tasksResponse.data

      setStats({
        attendance: attendanceData.length,
        tasks: tasksData.length,
        salary: 0, // You can calculate this from salary data
        leaves: 0  // You can calculate this from leave data
      })

      // Create recent activity from combined data
      const activity = [
        ...attendanceData.slice(0, 3).map(record => ({
          type: 'attendance',
          message: `Checked in at ${new Date(record.check_in).toLocaleTimeString()}`,
          time: record.check_in,
          icon: Clock
        })),
        ...tasksData.slice(0, 3).map(task => ({
          type: 'task',
          message: `Task assigned: ${task.title}`,
          time: task.created_at,
          icon: CheckSquare
        }))
      ].sort((a, b) => new Date(b.time) - new Date(a.time)).slice(0, 5)

      setRecentActivity(activity)
    } catch (error) {
      console.error('Error fetching dashboard data:', error)
    }
  }

  const StatCard = ({ icon: Icon, title, value, color }) => (
    <div className="card group">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-gray-400 text-sm">{title}</p>
          <p className="text-2xl font-bold text-white mt-1">{value}</p>
        </div>
        <div className={`p-3 rounded-lg ${color} group-hover:scale-110 transition-transform`}>
          <Icon className="h-6 w-6 text-white" />
        </div>
      </div>
    </div>
  )

  return (
    <div className="min-h-screen bg-netflix-black py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Welcome Section */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-white mb-2">
            Welcome back, {user?.full_name}!
          </h1>
          <p className="text-gray-400">
            Here's what's happening with your account today.
          </p>
        </div>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <StatCard
            icon={Clock}
            title="Attendance Records"
            value={stats.attendance}
            color="bg-blue-600"
          />
          <StatCard
            icon={CheckSquare}
            title="Active Tasks"
            value={stats.tasks}
            color="bg-green-600"
          />
          <StatCard
            icon={DollarSign}
            title="Salary Records"
            value={stats.salary}
            color="bg-yellow-600"
          />
          <StatCard
            icon={Calendar}
            title="Leave Balance"
            value={stats.leaves}
            color="bg-purple-600"
          />
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Recent Activity */}
          <div className="card">
            <h2 className="text-xl font-semibold text-white mb-4 flex items-center">
              <TrendingUp className="h-5 w-5 mr-2 text-netflix-red" />
              Recent Activity
            </h2>
            <div className="space-y-4">
              {recentActivity.length > 0 ? (
                recentActivity.map((activity, index) => (
                  <div key={index} className="flex items-center space-x-3 p-3 bg-netflix-gray rounded-lg">
                    <div className="p-2 bg-netflix-red rounded-lg">
                      <activity.icon className="h-4 w-4 text-white" />
                    </div>
                    <div className="flex-1">
                      <p className="text-white text-sm">{activity.message}</p>
                      <p className="text-gray-400 text-xs">
                        {new Date(activity.time).toLocaleDateString()} at{' '}
                        {new Date(activity.time).toLocaleTimeString()}
                      </p>
                    </div>
                  </div>
                ))
              ) : (
                <p className="text-gray-400 text-center py-4">No recent activity</p>
              )}
            </div>
          </div>

          {/* Quick Actions */}
          <div className="card">
            <h2 className="text-xl font-semibold text-white mb-4 flex items-center">
              <User className="h-5 w-5 mr-2 text-netflix-red" />
              Quick Actions
            </h2>
            <div className="grid grid-cols-2 gap-4">
              <a
                href="/attendance"
                className="p-4 bg-netflix-gray rounded-lg text-center hover:bg-netflix-red transition-colors group"
              >
                <Clock className="h-6 w-6 text-netflix-red group-hover:text-white mx-auto mb-2" />
                <span className="text-white text-sm">Mark Attendance</span>
              </a>
              <a
                href="/tasks"
                className="p-4 bg-netflix-gray rounded-lg text-center hover:bg-netflix-red transition-colors group"
              >
                <CheckSquare className="h-6 w-6 text-netflix-red group-hover:text-white mx-auto mb-2" />
                <span className="text-white text-sm">View Tasks</span>
              </a>
              <a
                href="/salary"
                className="p-4 bg-netflix-gray rounded-lg text-center hover:bg-netflix-red transition-colors group"
              >
                <DollarSign className="h-6 w-6 text-netflix-red group-hover:text-white mx-auto mb-2" />
                <span className="text-white text-sm">Salary Info</span>
              </a>
              <a
                href="/profile"
                className="p-4 bg-netflix-gray rounded-lg text-center hover:bg-netflix-red transition-colors group"
              >
                <User className="h-6 w-6 text-netflix-red group-hover:text-white mx-auto mb-2" />
                <span className="text-white text-sm">My Profile</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard