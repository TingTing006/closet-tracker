# ClosetTracker

**Shop smarter. Wear more. Make every purchase count.**

![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Next.js](https://img.shields.io/badge/Next.js-Frontend-black)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1)

## The Story Behind ClosetTracker

As a self-proclaimed shopping addict and fashion enthusiast, I've accumulated quite the wardrobe over the years. Yet, despite having a closet full of clothes, I still find myself thinking, "I have nothing to wear."

I started wondering:

- How often do I actually wear the clothes I buy?
- Was that expensive purchase really worth it?
- How many pieces are sitting untouched in my closet?
- Do I really need another pair of jeans?

These questions inspired ClosetTracker, a passion project that combines my love for fashion with my interest in technology and software engineering.

My goal is to build a platform that goes beyond simply organizing clothes. I want to help people understand their purchasing habits, rediscover their existing wardrobes, make more intentional shopping decisions, and get more value out of what they already own.

What started as an idea to better understand my own shopping habits is something I hope to eventually develop into a product that others can benefit from.

## About the Project

ClosetTracker is a full-stack digital wardrobe management application designed to help users organize their clothing, track clothing usage, analyze purchasing habits, and make informed wardrobe decisions.

By combining wardrobe organization with data-driven insights, ClosetTracker aims to encourage mindful consumption and help users maximize the value of their existing wardrobes without sacrificing their love for fashion.

## Planned Core Features

### Digital Wardrobe
- Add, edit, and remove clothing items
- Upload clothing photos
- Record categories, brands, purchase prices, and purchase dates
- Search, sort, and filter clothing items

### Wear Tracking
- Record when individual clothing items are worn
- Track total wear counts and wear frequency
- View historical clothing usage

### Cost-per-Wear Analytics
- Calculate the cost per wear of individual clothing items
- Track overall wardrobe spending
- Identify frequently worn and underutilized purchases
- Provide insights into purchasing habits

### Closet Clean-Out
- Identify rarely worn and never-worn clothing
- Highlight underutilized wardrobe items
- Support informed decisions about what to keep, donate, or sell

### User Accounts
- Secure registration and authentication
- Personalized digital wardrobes
- Private and persistent user data
- Responsive interface for desktop and mobile browsers

## Cost per Wear

One of the central concepts behind ClosetTracker is cost per wear:

Cost per Wear = Purchase Price / Number of Wears

For example:

| Clothing Item | Purchase Price | Times Worn | Cost per Wear |
| --- | ---: | ---: | ---: |
| Black Hoodie | $60 | 30 | $2.00 |
| Designer Jacket | $250 | 5 | $50.00 |
| Blue Jeans | $80 | 40 | $2.00 |

An expensive item is not necessarily a poor purchase, and an inexpensive item is not necessarily a good one. How often we use what we buy can provide a more meaningful perspective on its value.

## Planned Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | Next.js, React, TypeScript |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| API Design | REST |
| Data Validation | Pydantic |
| Database | PostgreSQL |
| Database ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Authentication | Supabase Auth |
| Image Storage | Supabase Storage |
| Backend Testing | Pytest |
| Frontend Testing | Vitest, React Testing Library |
| CI/CD | GitHub Actions |
| Deployment | Vercel, Render, Supabase |
| Development Tools | VS Code, Git, GitHub |

## Proposed System Architecture

```mermaid
flowchart TD
    A[User] --> B[Next.js Frontend]
    B <-->|REST API / HTTPS / JSON| C[FastAPI Backend]
    C <--> D[PostgreSQL Database]
    C <--> E[Supabase Storage]
    B <--> F[Supabase Auth]
    C -.->|Validate access tokens| F
```

The application will follow a client-server architecture, with a Next.js frontend and a dedicated FastAPI backend.

The backend will be organized as a modular monolith, separating API routes, business logic, data validation, and database access.

This architecture is intended to support:

- Separation of concerns
- Maintainability and testability
- Independent frontend and backend development
- Future feature expansion
- Potential mobile application integration
- Scalability as the user base grows

## Development Roadmap

- [x] Initialize project repository
- [x] Select core technology stack
- [x] Define initial product requirements
- [x] Outline proposed system architecture
- [ ] Set up FastAPI backend
- [ ] Establish frontend-backend communication
- [ ] Implement clothing inventory management
- [ ] Integrate PostgreSQL database
- [ ] Implement authentication and authorization
- [ ] Develop wear tracking functionality
- [ ] Implement cost-per-wear calculations
- [ ] Build wardrobe analytics dashboard
- [ ] Develop closet clean-out functionality
- [ ] Implement clothing photo uploads
- [ ] Add search, sorting, and filtering
- [ ] Improve responsive UI and user experience
- [ ] Establish automated testing and CI/CD
- [ ] Complete production readiness checks
- [ ] Deploy initial MVP

## Future Vision
# ClosetTracker

**Shop smarter. Wear more. Make every purchase count.**

![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Next.js](https://img.shields.io/badge/Next.js-Frontend-black)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1)

## The Story Behind ClosetTracker

As a self-proclaimed shopping addict and fashion enthusiast, I've accumulated quite the wardrobe over the years. Yet, despite having a closet full of clothes, I still find myself thinking, "I have nothing to wear."

I started wondering:

- How often do I actually wear the clothes I buy?
- Was that expensive purchase really worth it?
- How many pieces are sitting untouched in my closet?
- Do I really need another pair of jeans?

These questions inspired ClosetTracker, a passion project that combines my love for fashion with my interest in technology and software engineering.

My goal is to build a platform that goes beyond simply organizing clothes. I want to help people understand their purchasing habits, rediscover their existing wardrobes, make more intentional shopping decisions, and get more value out of what they already own.

What started as an idea to better understand my own shopping habits is something I hope to eventually develop into a product that others can benefit from.

## About the Project

ClosetTracker is a full-stack digital wardrobe management application designed to help users organize their clothing, track clothing usage, analyze purchasing habits, and make informed wardrobe decisions.

By combining wardrobe organization with data-driven insights, ClosetTracker aims to encourage mindful consumption and help users maximize the value of their existing wardrobes without sacrificing their love for fashion.

## Planned Core Features

### Digital Wardrobe
- Add, edit, and remove clothing items
- Upload clothing photos
- Record categories, brands, purchase prices, and purchase dates
- Search, sort, and filter clothing items

### Wear Tracking
- Record when individual clothing items are worn
- Track total wear counts and wear frequency
- View historical clothing usage

### Cost-per-Wear Analytics
- Calculate the cost per wear of individual clothing items
- Track overall wardrobe spending
- Identify frequently worn and underutilized purchases
- Provide insights into purchasing habits

### Closet Clean-Out
- Identify rarely worn and never-worn clothing
- Highlight underutilized wardrobe items
- Support informed decisions about what to keep, donate, or sell

### User Accounts
- Secure registration and authentication
- Personalized digital wardrobes
- Private and persistent user data
- Responsive interface for desktop and mobile browsers

## Cost per Wear

One of the central concepts behind ClosetTracker is cost per wear:

Cost per Wear = Purchase Price / Number of Wears

For example:

| Clothing Item | Purchase Price | Times Worn | Cost per Wear |
| --- | ---: | ---: | ---: |
| Black Hoodie | $60 | 30 | $2.00 |
| Designer Jacket | $250 | 5 | $50.00 |
| Blue Jeans | $80 | 40 | $2.00 |

An expensive item is not necessarily a poor purchase, and an inexpensive item is not necessarily a good one. How often we use what we buy can provide a more meaningful perspective on its value.

## Planned Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | Next.js, React, TypeScript |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| API Design | REST |
| Data Validation | Pydantic |
| Database | PostgreSQL |
| Database ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Authentication | Supabase Auth |
| Image Storage | Supabase Storage |
| Backend Testing | Pytest |
| Frontend Testing | Vitest, React Testing Library |
| CI/CD | GitHub Actions |
| Deployment | Vercel, Render, Supabase |
| Development Tools | VS Code, Git, GitHub |

## Proposed System Architecture

```mermaid
flowchart TD
    A[User] --> B[Next.js Frontend]
    B <-->|REST API / HTTPS / JSON| C[FastAPI Backend]
    C <--> D[PostgreSQL Database]
    C <--> E[Supabase Storage]
    B <--> F[Supabase Auth]
    C -.->|Validate access tokens| F
```

The application will follow a client-server architecture, with a Next.js frontend and a dedicated FastAPI backend.

The backend will be organized as a modular monolith, separating API routes, business logic, data validation, and database access.

This architecture is intended to support:

- Separation of concerns
- Maintainability and testability
- Independent frontend and backend development
- Future feature expansion
- Potential mobile application integration
- Scalability as the user base grows

## Development Roadmap

- [x] Initialize project repository
- [x] Select core technology stack
- [x] Define initial product requirements
- [x] Outline proposed system architecture
- [ ] Set up FastAPI backend
- [ ] Establish frontend-backend communication
- [ ] Implement clothing inventory management
- [ ] Integrate PostgreSQL database
- [ ] Implement authentication and authorization
- [ ] Develop wear tracking functionality
- [ ] Implement cost-per-wear calculations
- [ ] Build wardrobe analytics dashboard
- [ ] Develop closet clean-out functionality
- [ ] Implement clothing photo uploads
- [ ] Add search, sorting, and filtering
- [ ] Improve responsive UI and user experience
- [ ] Establish automated testing and CI/CD
- [ ] Complete production readiness checks
- [ ] Deploy initial MVP

## Future Vision

Beyond the initial MVP, potential enhancements include:

- Digital outfit planning
- Outfit calendar and scheduling
- Personalized outfit recommendations
- AI-assisted clothing recognition
- Weather-based outfit suggestions
- Shopping wishlist and purchase evaluation
- Donation and resale tracking
- Dedicated iOS and Android applications

The long-term vision is to develop ClosetTracker into a practical and accessible wardrobe management platform for real users.

## Development Approach

This project is being developed incrementally using an issue-driven software engineering workflow:

1. Define requirements and acceptance criteria
2. Create GitHub issues and dedicated branches
3. Implement features in manageable increments
4. Write and run automated tests
5. Review changes through pull requests
6. Merge completed work into the main branch

The project emphasizes modularity, separation of concerns, maintainability, and extensibility.

## Project Status

ClosetTracker is currently in its initial planning and development phase.

The repository and Next.js starter project have been initialized. The features, architecture, and technologies outlined above represent the planned implementation and will be updated as development progresses.

---

Built with a love for fashion, technology, and the belief that a full closet should never mean having nothing to wear.
Beyond the initial MVP, potential enhancements include:

- Digital outfit planning
- Outfit calendar and scheduling
- Personalized outfit recommendations
- AI-assisted clothing recognition
- Weather-based outfit suggestions
- Shopping wishlist and purchase evaluation
- Donation and resale tracking
- Dedicated iOS and Android applications

The long-term vision is to develop ClosetTracker into a practical and accessible wardrobe management platform for real users.

## Development Approach

This project is being developed incrementally using an issue-driven software engineering workflow:

1. Define requirements and acceptance criteria
2. Create GitHub issues and dedicated branches
3. Implement features in manageable increments
4. Write and run automated tests
5. Review changes through pull requests
6. Merge completed work into the main branch

The project emphasizes modularity, separation of concerns, maintainability, and extensibility.

## Project Status

ClosetTracker is currently in its initial planning and development phase.

The repository and Next.js starter project have been initialized. The features, architecture, and technologies outlined above represent the planned implementation and will be updated as development progresses.

---

Built with a love for fashion, technology, and the belief that a full closet should never mean having nothing to wear.