import React, { useState } from 'react'

const Register = () => {
  const [formData, setFormData] = useState({
    full_name: '',
    email: '',
    phone: '',
    role: 'employee',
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
    alert('Registration functionality will be implemented with backend integration')
    // For now, redirect to login
    window.location.href = '/login'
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
        maxWidth: '450px'
      }}>
        <h2 style={{
          textAlign: 'center',
          fontSize: '2rem',
          marginBottom: '0.5rem',
          color: 'white'
        }}>
          Create Account
        </h2>
        <p style={{
          textAlign: 'center',
          color: '#CCCCCC',
          marginBottom: '2rem'
        }}>
          Join AIKshetratech Solutions
        </p>

        <form onSubmit={handleSubmit}>
          <div style={{ marginBottom: '1rem' }}>
            <label style={{ display: 'block', color: '#CCCCCC', marginBottom: '0.5rem' }}>
              Full Name
            </label>
            <input
              type="text"
              name="full_name"
              value={formData.full_name}
              onChange={handleChange}
              required
              style={{
                width: '100%',
                padding: '0.75rem',
                backgroundColor: '#2D2D2D',
                border: '1px solid #444',
                borderRadius: '6px',
                color: 'white'
              }}
              placeholder="Enter your full name"
            />
          </div>

          <div style={{ marginBottom: '1rem' }}>
            <label style={{ display: 'block', color: '#CCCCCC', marginBottom: '0.5rem' }}>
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
                color: 'white'
              }}
              placeholder="Enter your email"
            />
          </div>

          <div style={{ marginBottom: '1rem' }}>
            <label style={{ display: 'block', color: '#CCCCCC', marginBottom: '0.5rem' }}>
              Phone Number
            </label>
            <input
              type="tel"
              name="phone"
              value={formData.phone}
              onChange={handleChange}
              required
              style={{
                width: '100%',
                padding: '0.75rem',
                backgroundColor: '#2D2D2D',
                border: '1px solid #444',
                borderRadius: '6px',
                color: 'white'
              }}
              placeholder="Enter your phone number"
            />
          </div>

          <div style={{ marginBottom: '1rem' }}>
            <label style={{ display: 'block', color: '#CCCCCC', marginBottom: '0.5rem' }}>
              Role
            </label>
            <select
              name="role"
              value={formData.role}
              onChange={handleChange}
              style={{
                width: '100%',
                padding: '0.75rem',
                backgroundColor: '#2D2D2D',
                border: '1px solid #444',
                borderRadius: '6px',
                color: 'white'
              }}
            >
              <option value="employee">Employee</option>
              <option value="trainee">Trainee</option>
              <option value="admin">Admin</option>
            </select>
          </div>

          <div style={{ marginBottom: '2rem' }}>
            <label style={{ display: 'block', color: '#CCCCCC', marginBottom: '0.5rem' }}>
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
                color: 'white'
              }}
              placeholder="Create a password"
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
            Create Account
          </button>
        </form>

        <p style={{
          textAlign: 'center',
          color: '#CCCCCC',
          marginTop: '1.5rem'
        }}>
          Already have an account?{' '}
          <a 
            href="/login" 
            style={{
              color: '#E50914',
              textDecoration: 'none'
            }}
            onMouseOver={(e) => e.target.style.textDecoration = 'underline'}
            onMouseOut={(e) => e.target.style.textDecoration = 'none'}
          >
            Sign in here
          </a>
        </p>
      </div>
    </div>
  )
}

export default Register