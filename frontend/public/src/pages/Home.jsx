import React from 'react'
import { Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { Calendar, CheckSquare, DollarSign, Users, Clock, Shield, MessageCircle } from 'lucide-react'

const Home = () => {
  const { isAuthenticated, user } = useAuth()

  const features = [
    {
      icon: <Clock className="h-12 w-12 text-netflix-red" />,
      title: 'Smart Attendance',
      description: 'GPS-based check-in/out with real-time tracking'
    },
    {
      icon: <CheckSquare className="h-12 w-12 text-netflix-red" />,
      title: 'Task Management',
      description: 'Assign, track, and complete tasks efficiently'
    },
    {
      icon: <DollarSign className="h-12 w-12 text-netflix-red" />,
      title: 'Salary Portal',
      description: 'View salary slips and payment history'
    },
    {
      icon: <Users className="h-12 w-12 text-netflix-red" />,
      title: 'Team Collaboration',
      description: 'Seamless communication across departments'
    },
    {
      icon: <Calendar className="h-12 w-12 text-netflix-red" />,
      title: 'Leave Management',
      description: 'Streamlined leave applications and approvals'
    },
    {
      icon: <Shield className="h-12 w-12 text-netflix-red" />,
      title: 'Admin Control',
      description: 'Complete administrative control and analytics'
    }
  ]

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative bg-gradient-to-br from-netflix-black via-netflix-dark to-netflix-black py-32">
        <div className="absolute inset-0 bg-netflix-gradient"></div>
        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h1 className="text-6xl font-bold mb-6 bg-gradient-to-r from-white to-gray-300 bg-clip-text text-transparent">
            AIKshetratech Solutions
          </h1>
          <p className="text-2xl mb-8 text-gray-300 max-w-3xl mx-auto">
            Revolutionizing workplace management with cutting-edge technology
          </p>
          <div className="flex gap-6 justify-center">
            {!isAuthenticated ? (
              <>
                <Link
                  to="/login"
                  className="bg-netflix-red text-white px-8 py-4 rounded-lg font-bold text-lg hover:bg-red-700 transition-colors transform hover:scale-105"
                >
                  Get Started
                </Link>
                <Link
                  to="/register"
                  className="border-2 border-netflix-red text-white px-8 py-4 rounded-lg font-bold text-lg hover:bg-netflix-red transition-colors"
                >
                  Join Our Team
                </Link>
              </>
            ) : (
              <div className="space-y-4">
                <p className="text-xl text-gray-300">Welcome back, {user?.full_name}!</p>
                <Link
                  to="/dashboard"
                  className="bg-netflix-red text-white px-8 py-4 rounded-lg font-bold text-lg hover:bg-red-700 transition-colors inline-block"
                >
                  Go to Dashboard
                </Link>
              </div>
            )}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-netflix-dark">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-4xl font-bold text-center mb-16 bg-gradient-to-r from-white to-gray-400 bg-clip-text text-transparent">
            Powerful Features
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {features.map((feature, index) => (
              <div
                key={index}
                className="bg-netflix-black p-6 rounded-lg border border-netflix-gray hover:border-netflix-red transition-all duration-300 hover:transform hover:-translate-y-2 group"
              >
                <div className="text-center mb-4 group-hover:scale-110 transition-transform">
                  {feature.icon}
                </div>
                <h3 className="text-xl font-semibold mb-3 text-white text-center group-hover:text-netflix-red transition-colors">
                  {feature.title}
                </h3>
                <p className="text-gray-400 text-center">
                  {feature.description}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Chatbot Widget */}
      <div className="fixed bottom-6 right-6 z-50">
        <button className="bg-netflix-red text-white p-4 rounded-full shadow-lg hover:bg-red-700 transition-colors transform hover:scale-110">
          <MessageCircle className="h-6 w-6" />
        </button>
      </div>
    </div>
  )
}

export default Home