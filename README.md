BSIT3c-DJANGO-KCCROOMTOURHUB

Penny Lane T. Fernandez

Ivy Marie A. Garsolao

Alexa A. Rival

This is the complete documentation file.
[kcc room tour documentation (1).pdf](https://github.com/user-attachments/files/35509778/kcc.room.tour.documentation.1.pdf)

**KCC ROOM TOUR HUB**


**INTRODUCTION**


**Background of the Project**

Kabankalan Catholic College (KCC) currently relies on physical campus visits and static
promotional materials to showcase its academic facilities, creating distance, scheduling, and
visibility barriers for prospective students, parents, and visitors. Traditional photos and brochures
cannot effectively convey the spatial layout and equipment of specialized rooms like Lab 1 and
Computer Lab 101, while campus information remains fragmented.
The KCC Room Tour Hub web application solves this by providing an interactive, 360°
virtual learning environment accessible anytime from any device. Through an integrated admin
panel, the system also centralizes and simplifies updates to institutional information and
specialized room showcases.


**Statement of the Problem or Project Objectives**

General Objective: Develop the KCC Room Tour Hub, a web-based interactive 360°
virtual tour platform enabling users to remotely explore Kabankalan Catholic College’s facilities
and special rooms.
Specific Objectives:
Frontend & 360° Experience: Build a responsive web portal with intuitive navigation
(Home, Rooms, About, Exit) and interactive 360° views of specialized learning environments
(such as Lab 1 and Computer Lab 101).
Backend & Database: Implement a relational database and an administrative panel
(KCC Admin) so staff can dynamically manage school information and room tour data.
Usability & Quality: Evaluate the platform’s accessibility, responsiveness, and overall
user experience across different devices.


**Significance of the Problem**

The proposed system, KCC Room Tour Hub, provides direct practical value to the
following beneficiaries:
Students and Prospective Enrollees: They gain a convenient, immersive way to explore
virtual 360 learning environments, classrooms, and specialized facilities (such as Lab 1 and ◦
Computer Lab 101) from anywhere without requiring physical presence on campus.
School Administrators and Staff: They benefit from a centralized management system
via the Admin Panel, enabling them to easily update institutional details, maintain accurate room
information, and manage virtual tour content.
Visitors, Parents, and Guests: They can seamlessly navigate through the halls of
Kabankalan Catholic College to familiarize themselves with the campus layout, improving
accessibility and overall institutional transparency.


**Alignment with Institutional Research Agenda and Sustainable Development Goals**

Institutional Research Priority (Educational Technology & Pedagogical Innovation):
Supports Kabankalan Catholic College’s commitment to innovation and quality education by
transforming physical campus facilities—such as Lab 1 and Computer Lab 101—into an
interactive 360° virtual learning environment.
SDG 4 (Quality Education): Promotes inclusive and accessible education by allowing
students and stakeholders to remotely explore campus halls and specialized laboratories from any
screen.
SDG 9 (Industry, Innovation, and Infrastructure): Modernizes the institution's digital
infrastructure through a custom web-based virtual tour platform and administrative management
system.


**Scope and Limitations**
**Component-Description & Coverage**

**Setting & Coverage**- Deployed specifically for Kabankalan Catholic College (KCC), providing a
web-based virtual 360° learning environment and campus tour covering special
instructional rooms (such as Lab 1 and Computer Lab 101) and institutional
background information.

**Core Modules**- Landing & Entry Portal: Introductory welcome screen with direct navigation
to the main dashboard. Interactive Dashboard (Home): Central hub
introducing the digital rooms experience with persistent sidebar navigation
(Home, Rooms, About, Exit).Special Rooms Virtual Tour Module: Directory
and interactive 360° viewer for exploring specific campus facilities and
laboratories. Institutional Profile (About Module): Dedicated section
displaying dynamic school information and background details. Content
Management / Admin Panel: Backend administrative interface (KCC Admin)
for adding and updating school profiles, room entries, and 360° tour assets.

**Technology Stack**- Web-based architecture utilizing Python / Django for backend processing and
administrative management (evidenced by the local port 127.0.0.1:8000 and
Django Admin interface), SQLite / PostgreSQL for relational database
storage, and HTML5, CSS3, JavaScript, and a 360° Panorama Viewer
library (e.g., Pannellum / Three.js) for the responsive dark-themed front-end
interface.

**Target Users**- Prospective and current students, visitors, parents, faculty members, and
designated System/School Administrators at Kabankalan Catholic College.

**Limitations**
Currently configured in a local development environment (127.0.0.1:8000) and requires
deployment to a live web server for public internet access. Coverage is limited to selected special
rooms and campus facilities rather than every building or classroom on campus. Dynamic
content (such as the About section) relies on manual data entry through the Admin Panel.
Real-time features such as live campus booking, user account registration for visitors, and VR
headset hardware integration are excluded from the current phase and recommended for future
updates.






