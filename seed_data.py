"""
Seed Data Script for SkillBarter
Run: python seed_data.py
Creates sample data for all models matching the database design.
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'skillbarter.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import UserProfile, UserCredentials, UserPrivacySettings
from skills.models import SkillCategory, Skill, SkillLevel, SkillProficiency, UserSkills
from listings.models import Service, ServiceSkill, Listing
from barter.models import (
    BarterRequest, Exchange, ExchangeHistory, Message, Review,
    EventType, Event, Notification, NotificationPreference, AuditLog,
    BarterRequestEvent, ExchangeEvent, MessageEvent, ReviewEvent
)


def create_seed_data():
    print("=" * 60)
    print("SkillBarter Database Seed Script")
    print("Creating sample data matching the database design...")
    print("=" * 60)
    
    # ==========================================
    # 1. SKILL CATEGORIES (SkillCategory)
    # ==========================================
    print("\n[1/12] Creating Skill Categories...")
    categories_data = [
        {"category_name": "Programming", "description": "Software development and coding skills"},
        {"category_name": "Design", "description": "Graphic design, UI/UX, and visual arts"},
        {"category_name": "Music", "description": "Musical instruments and composition"},
        {"category_name": "Languages", "description": "Foreign language skills"},
        {"category_name": "Business", "description": "Business, marketing, and finance skills"},
    ]
    categories = {}
    for data in categories_data:
        cat, created = SkillCategory.objects.get_or_create(**data)
        categories[data["category_name"]] = cat
        print(f"  {'+ Created' if created else '> Exists'}: {cat.category_name}")
    
    # ==========================================
    # 2. SKILL LEVELS (SkillLevel)
    # ==========================================
    print("\n[2/12] Creating Skill Levels...")
    levels_data = [
        {"level_name": "Beginner", "description": "Basic understanding, learning phase"},
        {"level_name": "Intermediate", "description": "Practical experience, can work independently"},
        {"level_name": "Advanced", "description": "Deep knowledge, can mentor others"},
        {"level_name": "Expert", "description": "Industry-leading expertise"},
    ]
    levels = {}
    for data in levels_data:
        level, created = SkillLevel.objects.get_or_create(**data)
        levels[data["level_name"]] = level
        print(f"  {'+ Created' if created else '> Exists'}: {level.level_name}")
    
    # ==========================================
    # 3. SKILLS (Skill)
    # ==========================================
    print("\n[3/12] Creating Skills...")
    skills_data = [
        {"skill_name": "Python", "description": "Python programming language", "category": categories["Programming"]},
        {"skill_name": "JavaScript", "description": "Web development with JavaScript", "category": categories["Programming"]},
        {"skill_name": "UI/UX Design", "description": "User interface and experience design", "category": categories["Design"]},
        {"skill_name": "Guitar", "description": "Acoustic and electric guitar", "category": categories["Music"]},
        {"skill_name": "Piano", "description": "Piano and keyboard instruments", "category": categories["Music"]},
        {"skill_name": "Spanish", "description": "Spanish language", "category": categories["Languages"]},
        {"skill_name": "French", "description": "French language", "category": categories["Languages"]},
        {"skill_name": "Marketing", "description": "Digital and traditional marketing", "category": categories["Business"]},
    ]
    skills = {}
    for data in skills_data:
        skill, created = Skill.objects.get_or_create(
            skill_name=data["skill_name"],
            defaults={"description": data["description"], "category": data["category"]}
        )
        skills[data["skill_name"]] = skill
        print(f"  {'+ Created' if created else '> Exists'}: {skill.skill_name}")
    
    # ==========================================
    # 4. SKILL PROFICIENCIES (SkillProficiency)
    # ==========================================
    print("\n[4/12] Creating Skill Proficiencies...")
    for skill in skills.values():
        for level in levels.values():
            prof, created = SkillProficiency.objects.get_or_create(skill=skill, level=level)
            if created:
                print(f"  + Created: {skill.skill_name} - {level.level_name}")
    
    # ==========================================
    # 5. USERS & PROFILES (UserProfile, UserCredentials, UserPrivacySettings)
    # ==========================================
    print("\n[5/12] Creating Users with Profiles, Credentials, and Privacy Settings...")
    users_data = [
        {"username": "alice", "email": "alice@example.com", "full_name": "Alice Johnson", "location": "New York, USA", "role": "user"},
        {"username": "bob", "email": "bob@example.com", "full_name": "Bob Smith", "location": "London, UK", "role": "user"},
        {"username": "charlie", "email": "charlie@example.com", "full_name": "Charlie Brown", "location": "Sydney, Australia", "role": "moderator"},
        {"username": "diana", "email": "diana@example.com", "full_name": "Diana Ross", "location": "Toronto, Canada", "role": "user"},
        {"username": "admin", "email": "admin@skillbarter.com", "full_name": "Admin User", "location": "Platform", "role": "admin"},
    ]
    users = {}
    for data in users_data:
        user, created = User.objects.get_or_create(
            username=data["username"],
            defaults={"email": data["email"]}
        )
        if created:
            user.set_password("password123")
            user.save()
        
        # Create or update UserProfile
        profile, p_created = UserProfile.objects.get_or_create(
            user=user,
            defaults={
                "full_name": data["full_name"],
                "location": data["location"],
                "role": data["role"],
                "bio": f"Hi, I'm {data['full_name']}. I love learning and sharing skills!"
            }
        )
        
        # Create UserCredentials
        creds, c_created = UserCredentials.objects.get_or_create(user=user)
        
        # Create UserPrivacySettings
        privacy, pr_created = UserPrivacySettings.objects.get_or_create(
            user=user,
            defaults={"is_profile_visible": True, "show_email": False, "show_phone": False}
        )
        
        users[data["username"]] = user
        print(f"  {'+ Created' if created else '> Exists'}: {user.username} (Profile, Credentials, Privacy)")
    
    # ==========================================
    # 6. USER SKILLS (UserSkills)
    # ==========================================
    print("\n[6/12] Assigning Skills to Users...")
    user_skills_data = [
        {"user": users["alice"], "skill": skills["Python"], "level": levels["Advanced"]},
        {"user": users["alice"], "skill": skills["JavaScript"], "level": levels["Intermediate"]},
        {"user": users["bob"], "skill": skills["Guitar"], "level": levels["Expert"]},
        {"user": users["bob"], "skill": skills["Piano"], "level": levels["Beginner"]},
        {"user": users["charlie"], "skill": skills["UI/UX Design"], "level": levels["Advanced"]},
        {"user": users["charlie"], "skill": skills["Marketing"], "level": levels["Intermediate"]},
        {"user": users["diana"], "skill": skills["Spanish"], "level": levels["Expert"]},
        {"user": users["diana"], "skill": skills["French"], "level": levels["Advanced"]},
    ]
    for data in user_skills_data:
        us, created = UserSkills.objects.get_or_create(
            user=data["user"], skill=data["skill"],
            defaults={"proficiency_level": data["level"]}
        )
        print(f"  {'+ Created' if created else '> Exists'}: {data['user'].username} - {data['skill'].skill_name}")
    
    # ==========================================
    # 7. SERVICES (Service)
    # ==========================================
    print("\n[7/12] Creating Services...")
    services_data = [
        {"owner": users["alice"], "title": "Python Tutoring", "description": "Learn Python from basics to advanced", "type": "offered"},
        {"owner": users["alice"], "title": "Web Development Help", "description": "Need help with React/Vue projects", "type": "requested"},
        {"owner": users["bob"], "title": "Guitar Lessons", "description": "Acoustic and electric guitar lessons for all levels", "type": "offered"},
        {"owner": users["charlie"], "title": "UI/UX Design Services", "description": "Professional interface design", "type": "offered"},
        {"owner": users["diana"], "title": "Spanish Tutoring", "description": "Native Spanish speaker offering lessons", "type": "offered"},
        {"owner": users["diana"], "title": "French Practice Partner", "description": "Looking for French conversation practice", "type": "requested"},
    ]
    services = {}
    for i, data in enumerate(services_data):
        svc, created = Service.objects.get_or_create(
            owner=data["owner"],
            service_title=data["title"],
            defaults={
                "service_description": data["description"],
                "service_type": data["type"]
            }
        )
        services[data["title"]] = svc
        print(f"  {'+ Created' if created else '> Exists'}: {data['title']}")
    
    # ==========================================
    # 8. SERVICE SKILLS (ServiceSkill)
    # ==========================================
    print("\n[8/12] Linking Skills to Services...")
    service_skills_data = [
        {"service": services["Python Tutoring"], "skill": skills["Python"], "level": levels["Advanced"]},
        {"service": services["Guitar Lessons"], "skill": skills["Guitar"], "level": levels["Expert"]},
        {"service": services["UI/UX Design Services"], "skill": skills["UI/UX Design"], "level": levels["Advanced"]},
        {"service": services["Spanish Tutoring"], "skill": skills["Spanish"], "level": levels["Expert"]},
    ]
    for data in service_skills_data:
        ss, created = ServiceSkill.objects.get_or_create(
            service=data["service"], skill=data["skill"],
            defaults={"proficiency_level": data["level"]}
        )
        if created:
            print(f"  + Created: {data['service'].service_title} - {data['skill'].skill_name}")
    
    # ==========================================
    # 9. LISTINGS (Listing)
    # ==========================================
    print("\n[9/12] Creating Listings...")
    listings_data = [
        {"creator": users["alice"], "title": "Python for Guitar!", 
         "description": "I'll teach you Python programming, looking for guitar lessons in exchange",
         "offered": services["Python Tutoring"], "desired": services["Guitar Lessons"], "status": "active"},
        {"creator": users["bob"], "title": "Guitar for Spanish",
         "description": "Expert guitarist offering lessons in exchange for Spanish tutoring",
         "offered": services["Guitar Lessons"], "desired": services["Spanish Tutoring"], "status": "active"},
        {"creator": users["charlie"], "title": "Design for Programming",
         "description": "Will design your app/website in exchange for coding help",
         "offered": services["UI/UX Design Services"], "desired": services["Python Tutoring"], "status": "active"},
    ]
    listings = {}
    for data in listings_data:
        listing, created = Listing.objects.get_or_create(
            creator=data["creator"],
            title=data["title"],
            defaults={
                "description": data["description"],
                "offered_service": data["offered"],
                "desired_service": data["desired"],
                "status": data["status"]
            }
        )
        listings[data["title"]] = listing
        print(f"  {'+ Created' if created else '> Exists'}: {data['title']}")
    
    # ==========================================
    # 10. EVENT TYPES (EventType)
    # ==========================================
    print("\n[10/12] Creating Event Types...")
    event_types_data = [
        {"event_type": "barter_request", "description": "A new barter request was made"},
        {"event_type": "barter_accepted", "description": "A barter request was accepted"},
        {"event_type": "barter_rejected", "description": "A barter request was rejected"},
        {"event_type": "exchange_started", "description": "An exchange has started"},
        {"event_type": "exchange_completed", "description": "An exchange was completed"},
        {"event_type": "new_message", "description": "A new message was received"},
        {"event_type": "new_review", "description": "A new review was posted"},
    ]
    event_types = {}
    for data in event_types_data:
        et, created = EventType.objects.get_or_create(**data)
        event_types[data["event_type"]] = et
        print(f"  {'+ Created' if created else '> Exists'}: {et.event_type}")
    
    # ==========================================
    # 11. BARTER REQUESTS & EXCHANGES
    # ==========================================
    print("\n[11/12] Creating Barter Requests and Exchanges...")
    # Create a barter request
    first_listing = list(listings.values())[0]
    barter_req, created = BarterRequest.objects.get_or_create(
        offered_service=first_listing.desired_service,
        requested_service=first_listing.offered_service,
        requester_user=users["bob"],
        receiver_user=first_listing.creator,
        defaults={"request_status": "accepted"}
    )
    print(f"  {'+ Created' if created else '> Exists'}: BarterRequest #{barter_req.id}")
    
    # Create an exchange for accepted request
    exchange, ex_created = Exchange.objects.get_or_create(
        barter_request=barter_req,
        defaults={"status": "in_progress"}
    )
    print(f"  {'+ Created' if ex_created else '> Exists'}: Exchange #{exchange.id}")
    
    # Create exchange history
    if ex_created:
        ExchangeHistory.objects.create(
            exchange=exchange,
            old_status="none",
            new_status="pending",
            change_reason="Exchange created",
            changed_by_user=users["alice"]
        )
        ExchangeHistory.objects.create(
            exchange=exchange,
            old_status="pending",
            new_status="in_progress",
            change_reason="Both parties confirmed",
            changed_by_user=users["bob"]
        )
        print("  + Created: Exchange History entries")
    
    # ==========================================
    # 12. MESSAGES, REVIEWS, NOTIFICATIONS
    # ==========================================
    print("\n[12/12] Creating Messages, Reviews, and Notifications...")
    
    # Messages
    msg1, created = Message.objects.get_or_create(
        sender=users["alice"],
        receiver=users["bob"],
        message_content="Hi Bob! I'm excited to start our skill exchange. When are you free for the first session?"
    )
    print(f"  {'+ Created' if created else '> Exists'}: Message from alice to bob")
    
    msg2, created = Message.objects.get_or_create(
        sender=users["bob"],
        receiver=users["alice"],
        message_content="Hi Alice! I'm free on weekends. How about Saturday 2pm?"
    )
    print(f"  {'+ Created' if created else '> Exists'}: Message from bob to alice")
    
    # Notifications
    event, ev_created = Event.objects.get_or_create(
        event_type=event_types["new_message"],
        receiver=users["bob"]
    )
    if ev_created:
        Notification.objects.create(
            receiver=users["bob"],
            event=event,
            priority="medium",
            delivery_status="delivered",
            is_seen_status=False
        )
        print("  + Created: Notification for new message")
    
    # Notification Preferences
    for et in event_types.values():
        for user in users.values():
            pref, created = NotificationPreference.objects.get_or_create(
                user=user, event_type=et,
                defaults={"mute_status": False}
            )
    print("  + Created: Notification Preferences for all users")
    
    # Audit Log
    AuditLog.objects.create(
        user=users["alice"],
        action="user_login",
        ip_address="192.168.1.1",
        device_id="chrome_windows_123"
    )
    AuditLog.objects.create(
        user=users["bob"],
        action="created_listing",
        ip_address="192.168.1.2",
        device_id="firefox_mac_456"
    )
    print("  + Created: Audit Log entries")
    
    # ==========================================
    # SUMMARY
    # ==========================================
    print("\n" + "=" * 60)
    print("SEED DATA CREATED SUCCESSFULLY!")
    print("=" * 60)
    print("\nDatabase now contains:")
    print(f"  • {SkillCategory.objects.count()} Skill Categories")
    print(f"  • {Skill.objects.count()} Skills")
    print(f"  • {SkillLevel.objects.count()} Skill Levels")
    print(f"  • {SkillProficiency.objects.count()} Skill Proficiencies")
    print(f"  • {User.objects.count()} Users")
    print(f"  • {UserProfile.objects.count()} User Profiles")
    print(f"  • {UserCredentials.objects.count()} User Credentials")
    print(f"  • {UserPrivacySettings.objects.count()} Privacy Settings")
    print(f"  • {UserSkills.objects.count()} User Skills")
    print(f"  • {Service.objects.count()} Services")
    print(f"  • {ServiceSkill.objects.count()} Service Skills")
    print(f"  • {Listing.objects.count()} Listings")
    print(f"  • {BarterRequest.objects.count()} Barter Requests")
    print(f"  • {Exchange.objects.count()} Exchanges")
    print(f"  • {ExchangeHistory.objects.count()} Exchange History entries")
    print(f"  • {EventType.objects.count()} Event Types")
    print(f"  • {Message.objects.count()} Messages")
    print(f"  • {Notification.objects.count()} Notifications")
    print(f"  • {NotificationPreference.objects.count()} Notification Preferences")
    print(f"  • {AuditLog.objects.count()} Audit Log entries")
    print("\nTest login credentials:")
    print("  Username: alice, bob, charlie, diana, admin")
    print("  Password: password123")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    create_seed_data()
