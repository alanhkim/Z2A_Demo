# Z2A Demo Project

## Project Overview

This is the **Z2A (Zero to AI) Demo** project - a comprehensive demonstration application showcasing modern cloud-native development practices with Microsoft technologies and Azure DevOps integration.

## Purpose

This project serves multiple purposes:

### 🎯 **Demonstration & Training**
- Illustrates best practices for full-stack application development
- Demonstrates Azure DevOps integration and CI/CD workflows
- Showcases GitHub Copilot capabilities for AI-assisted development

### 🏗️ **Architecture Example**
- **Frontend**: React with TypeScript, Vite build system, and Tailwind CSS
- **Backend**: Node.js/Express API with TypeScript
- **Database**: Structured data models for e-commerce operations
- **Infrastructure**: Docker containerization and cloud-native deployment patterns

### 💼 **Business Scenario**
The application simulates an **e-commerce platform** with:
- Product catalog management
- Order processing and tracking
- Branch/headquarters management
- Supplier coordination
- Delivery logistics

## Key Features

- 🛒 **Shopping Cart**: Full cart management with context API
- 👤 **Authentication**: User login and session management
- 🎨 **Theme Support**: Light/dark mode with customizable themes
- 📦 **Product Management**: Admin interface for product CRUD operations
- 🚚 **Order Tracking**: Comprehensive order and delivery management
- 🔐 **Security**: Built-in security scanning and vulnerability checks

## Technology Stack

### Frontend
- React 18+ with TypeScript
- Vite for fast builds and HMR
- Tailwind CSS for styling
- React Router for navigation
- Context API for state management

### Backend
- Node.js with Express
- TypeScript for type safety
- RESTful API design
- Swagger/OpenAPI documentation
- Vitest for testing

### DevOps
- Azure DevOps for project management
- GitHub integration
- Docker containerization
- Automated testing and builds

## Project Structure

```
Z2A_Demo/
├── api/              # Backend API service
│   ├── src/
│   │   ├── models/   # Data models
│   │   └── routes/   # API endpoints
│   └── tests/
├── frontend/         # React frontend application
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   └── api/
│   └── public/
├── infra/            # Infrastructure and deployment
└── docs/             # Documentation
```

## Getting Started

### Prerequisites
- Node.js 18+ 
- npm or yarn
- Git
- Azure DevOps account (for ADO integration)

### Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   npm install
   ```

3. Build the API:
   ```bash
   npm run build --workspace=api
   ```

4. Build the Frontend:
   ```bash
   npm run build --workspace=frontend
   ```

## Documentation

- [Architecture](./docs/architecture.md)
- [Build Instructions](./docs/build.md)
- [Deployment Guide](./docs/deployment.md)
- [Demo Script](./docs/demo-script.md)
- [Model Comparison](./docs/model-comparison.md)

## Azure DevOps Integration

This project is configured for Azure DevOps:
- **Organization**: octodemo-msft
- **Project**: msft-common-demos-adogh-solid-potato
- **Repository**: adogh-solid-potato-migrate

Work items, pull requests, and pipelines are managed through Azure DevOps for full ALM lifecycle demonstration.

## Contributing

This is a demonstration project for training and showcasing purposes. 

## License

See [SECURITY.md](./SECURITY.md) for security policies.

---

**Built with ❤️ for demonstrating Microsoft development practices and AI-assisted coding with GitHub Copilot**
