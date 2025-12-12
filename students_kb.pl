% ------------------------
% Facts
% ------------------------

% student(Name, Major, Year).
student(alex, computer_science, sophomore).
student(bella, mathematics, freshman).
student(charlie, physics, junior).
student(diana, computer_science, senior).
student(eric, biology, sophomore).
student(fiona, mathematics, senior).

% enrolled_in(Student, Course).
enrolled_in(alex, cs101).
enrolled_in(alex, math101).
enrolled_in(bella, math101).
enrolled_in(charlie, phys201).
enrolled_in(diana, cs301).
enrolled_in(eric, bio101).
enrolled_in(fiona, math301).

% club_member(Student, Club).
club_member(alex, robotics).
club_member(bella, chess).
club_member(charlie, astronomy).
club_member(diana, robotics).
club_member(eric, biology_club).
club_member(fiona, chess).

% ------------------------
% Rules
% ------------------------

% A student is in STEM if their major is computer science, mathematics, physics, or biology
stem_student(Student) :-
    student(Student, Major, _),
    member(Major, [computer_science, mathematics, physics, biology]).

% A student is in upperclass if they are junior or senior
upperclass(Student) :-
    student(Student, _, Year),
    member(Year, [junior, senior]).

% A student is taking a course if they are enrolled in it
taking_course(Student, Course) :-
    enrolled_in(Student, Course).

% Students are peers if they share the same major
peers(Student1, Student2) :-
    student(Student1, Major, _),
    student(Student2, Major, _),
    Student1 \= Student2.

% Students are in the same club
same_club(Student1, Student2) :-
    club_member(Student1, Club),
    club_member(Student2, Club),
    Student1 \= Student2.

% A student is busy if they are taking more than one course
busy_student(Student) :-
    findall(Course, enrolled_in(Student, Course), Courses),
    length(Courses, N),
    N > 1.
