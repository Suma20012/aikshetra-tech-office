import React from 'react'
import { Link, useLocation } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

const Navbar = () => {
  const { user, logout, isAuthenticated } = useAuth()
  const location = useLocation()

  const handleLogout = () => {
    logout()
  }

  return (
    <nav className="bg-netflix-black border-b border-netflix-gray p-4">
      <div className="max-w-7xl mx-auto flex justify-between items-center">
        <Link to="/" className="text-2xl font-bold text-netflix-red">
          AIKshetratech
        </Link>

        <div className="flex items-center space-x-6">
          {isAuthenticated ? (
            <>
              <Link 
                to="/dashboard" 
                className={`${location.pathname === '/dashboard' ? 'text-white' : 'text-gray-400'} hover:text-white`}
              >
                Dashboard
              </Link>
              <span className="text-gray-300">Welcome, {user?.full_name}</span>
              <button 
                onClick={handleLogout}
                className="text-gray-400 hover:text-white"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link 
                to="/login" 
                className={`${location.pathname === '/login' ? 'text-white' : 'text-gray-400'} hover:text-white`}
              >
                Login
              </Link>
              <Link 
                to="/register" 
                className="bg-netflix-red text-white px-4 py-2 rounded hover:bg-red-700"
              >
                Register
              </Link>
            </>
          )}
        </div>
      </div>
    </nav>
  )
}

export default Navbar