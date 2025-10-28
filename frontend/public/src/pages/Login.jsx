import React, { useState } from 'react'

const Login = () => {
  const [formData, setFormData] = useState({
    email: '',
    password: ''
  })

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    alert('Login functionality will be implemented with backend integration')
    // For now, redirect to dashboard
    window.location.href = '/dashboard'
  }

  return (
    <div style={{
      minHeight: '80vh',
      display: 'flex',
      justifyContent: 'center',
      alignItems: 'center',
      padding: '2rem'
    }}>
      <div style={{
        backgroundColor: '#1A1A1A',
        padding: '3rem',
        borderRadius: '12px',
        border: '1px solid #333',
        width: '100%',
        maxWidth: '400px'
      }}>
        <h2 style={{
          textAlign: 'center',
          fontSize: '2rem',
          marginBottom: '0.5rem',
          color: 'white'
        }}>
          Welcome Back
        </h2>
        <p style={{
          textAlign: 'center',
          color: '#CCCCCC',
          marginBottom: '2rem'
        }}>
          Sign in to your account
        </p>

        <form onSubmit={handleSubmit}>
          <div style={{ marginBottom: '1.5rem' }}>
            <label style={{
              display: 'block',
              color: '#CCCCCC',
              marginBottom: '0.5rem'
            }}>
              Email Address
            </label>
            <input
              type="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              required
              style={{
                width: '100%',
                padding: '0.75rem',
                backgroundColor: '#2D2D2D',
                border: '1px solid #444',
                borderRadius: '6px',
                color: 'white',
                fontSize: '1rem'
              }}
              placeholder="Enter your email"
            />
          </div>

          <div style={{ marginBottom: '2rem' }}>
            <label style={{
              display: 'block',
              color: '#CCCCCC',
              marginBottom: '0.5rem'
            }}>
              Password
            </label>
            <input
              type="password"
              name="password"
              value={formData.password}
              onChange={handleChange}
              required
              style={{
                width: '100%',
                padding: '0.75rem',
                backgroundColor: '#2D2D2D',
                border: '1px solid #444',
                borderRadius: '6px',
                color: 'white',
                fontSize: '1rem'
              }}
              placeholder="Enter your password"
            />
          </div>

          <button
            type="submit"
            style={{
              width: '100%',
              backgroundColor: '#E50914',
              color: 'white',
              padding: '0.75rem',
              border: 'none',
              borderRadius: '6px',
              fontSize: '1.1rem',
              fontWeight: 'bold',
              cursor: 'pointer',
              transition: 'background-color 0.3s'
            }}
            onMouseOver={(e) => e.target.style.backgroundColor = '#B81D24'}
            onMouseOut={(e) => e.target.style.backgroundColor = '#E50914'}
          >
            Sign In
          </button>
        </form>

        <p style={{
          textAlign: 'center',
          color: '#CCCCCC',
          marginTop: '1.5rem'
        }}>
          Don't have an account?{' '}
          <a 
            href="/register" 
            style={{
              color: '#E50914',
              textDecoration: 'none'
            }}
            onMouseOver={(e) => e.target.style.textDecoration = 'underline'}
            onMouseOut={(e) => e.target.style.textDecoration = 'none'}
          >
            Register here
          </a>
        </p>
      </div>
    </div>
  )
}

export default Login