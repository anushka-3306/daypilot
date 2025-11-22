--
-- PostgreSQL database dump
--

-- Dumped from database version 15.4
-- Dumped by pg_dump version 15.4

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: daily_adjustments; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.daily_adjustments (
    id integer NOT NULL,
    user_id integer,
    reason character varying NOT NULL,
    suggestion character varying NOT NULL,
    date date,
    created_at timestamp without time zone,
    subject character varying(255) DEFAULT 'Adjustment'::character varying NOT NULL
);


ALTER TABLE public.daily_adjustments OWNER TO postgres;

--
-- Name: daily_adjustments_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.daily_adjustments_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.daily_adjustments_id_seq OWNER TO postgres;

--
-- Name: daily_adjustments_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.daily_adjustments_id_seq OWNED BY public.daily_adjustments.id;


--
-- Name: habit_logs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.habit_logs (
    id integer NOT NULL,
    habit_id integer NOT NULL,
    date date NOT NULL,
    is_completed boolean
);


ALTER TABLE public.habit_logs OWNER TO postgres;

--
-- Name: habit_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.habit_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.habit_logs_id_seq OWNER TO postgres;

--
-- Name: habit_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.habit_logs_id_seq OWNED BY public.habit_logs.id;


--
-- Name: habits; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.habits (
    id integer NOT NULL,
    user_id integer NOT NULL,
    name character varying NOT NULL,
    created_at date,
    is_active boolean
);


ALTER TABLE public.habits OWNER TO postgres;

--
-- Name: habits_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.habits_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.habits_id_seq OWNER TO postgres;

--
-- Name: habits_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.habits_id_seq OWNED BY public.habits.id;


--
-- Name: push_subscriptions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.push_subscriptions (
    id integer NOT NULL,
    user_id integer NOT NULL,
    endpoint character varying NOT NULL,
    p256dh character varying NOT NULL,
    auth character varying NOT NULL
);


ALTER TABLE public.push_subscriptions OWNER TO postgres;

--
-- Name: push_subscriptions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.push_subscriptions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.push_subscriptions_id_seq OWNER TO postgres;

--
-- Name: push_subscriptions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.push_subscriptions_id_seq OWNED BY public.push_subscriptions.id;


--
-- Name: quick_links; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.quick_links (
    id integer NOT NULL,
    title character varying NOT NULL,
    url character varying NOT NULL,
    icon character varying,
    user_id integer
);


ALTER TABLE public.quick_links OWNER TO postgres;

--
-- Name: quick_links_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.quick_links_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.quick_links_id_seq OWNER TO postgres;

--
-- Name: quick_links_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.quick_links_id_seq OWNED BY public.quick_links.id;


--
-- Name: reminder_logs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.reminder_logs (
    id integer NOT NULL,
    user_id integer,
    type character varying NOT NULL,
    title character varying NOT NULL,
    message character varying NOT NULL,
    date date,
    sent_at timestamp without time zone
);


ALTER TABLE public.reminder_logs OWNER TO postgres;

--
-- Name: reminder_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.reminder_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.reminder_logs_id_seq OWNER TO postgres;

--
-- Name: reminder_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.reminder_logs_id_seq OWNED BY public.reminder_logs.id;


--
-- Name: settings; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.settings (
    id integer NOT NULL,
    user_id integer,
    theme character varying,
    accent_color character varying,
    font character varying,
    profile_visibility character varying,
    privacy_mode boolean,
    email_notifications boolean,
    push_notifications boolean,
    dnd_start character varying,
    dnd_end character varying,
    timetable_notifications boolean DEFAULT true,
    habit_notifications boolean DEFAULT true,
    daily_email_report boolean DEFAULT true,
    daily_email_time time without time zone DEFAULT '21:30:00'::time without time zone,
    habit_reminder_time time without time zone DEFAULT '08:00:00'::time without time zone
);


ALTER TABLE public.settings OWNER TO postgres;

--
-- Name: settings_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.settings_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.settings_id_seq OWNER TO postgres;

--
-- Name: settings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.settings_id_seq OWNED BY public.settings.id;


--
-- Name: timetables; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.timetables (
    id integer NOT NULL,
    subject character varying NOT NULL,
    day character varying NOT NULL,
    start_time character varying NOT NULL,
    end_time character varying NOT NULL,
    user_id integer
);


ALTER TABLE public.timetables OWNER TO postgres;

--
-- Name: timetables_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.timetables_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.timetables_id_seq OWNER TO postgres;

--
-- Name: timetables_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.timetables_id_seq OWNED BY public.timetables.id;


--
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    id integer NOT NULL,
    email character varying NOT NULL,
    password character varying NOT NULL,
    full_name character varying NOT NULL,
    role character varying NOT NULL,
    dob timestamp without time zone NOT NULL,
    created_at timestamp without time zone,
    last_login timestamp without time zone
);


ALTER TABLE public.users OWNER TO postgres;

--
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.users_id_seq OWNER TO postgres;

--
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- Name: daily_adjustments id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.daily_adjustments ALTER COLUMN id SET DEFAULT nextval('public.daily_adjustments_id_seq'::regclass);


--
-- Name: habit_logs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.habit_logs ALTER COLUMN id SET DEFAULT nextval('public.habit_logs_id_seq'::regclass);


--
-- Name: habits id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.habits ALTER COLUMN id SET DEFAULT nextval('public.habits_id_seq'::regclass);


--
-- Name: push_subscriptions id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.push_subscriptions ALTER COLUMN id SET DEFAULT nextval('public.push_subscriptions_id_seq'::regclass);


--
-- Name: quick_links id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.quick_links ALTER COLUMN id SET DEFAULT nextval('public.quick_links_id_seq'::regclass);


--
-- Name: reminder_logs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.reminder_logs ALTER COLUMN id SET DEFAULT nextval('public.reminder_logs_id_seq'::regclass);


--
-- Name: settings id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.settings ALTER COLUMN id SET DEFAULT nextval('public.settings_id_seq'::regclass);


--
-- Name: timetables id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.timetables ALTER COLUMN id SET DEFAULT nextval('public.timetables_id_seq'::regclass);


--
-- Name: users id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- Data for Name: daily_adjustments; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.daily_adjustments (id, user_id, reason, suggestion, date, created_at, subject) FROM stdin;
16	1	rescheduled to 2:00 p.m.	📣 **TOC Lecture Rescheduled** 🔄\nYour **TOC Lecture** has been rescheduled to 14:00 (2:00 p.m.) 🕒.\n\nLet's take a look at your updated schedule for the day:\n* **SE Lecture** (09:00:00-10:00:00) 📚\n* **DC Lab** (10:00:00-12:00:00) ⚗️\n* **Break** (12:00:00-13:00:00) 🍔\n* **Free Slot** (13:00:00-14:00:00) 🕒\n* **TOC Lecture** (14:00-15:00) 📝\n\nMake sure to update your plans and be ready for the **TOC Lecture** at the new time 📅. If you have any other schedule changes or need help with anything else, feel free to ask! 🤔	2025-11-05	2025-11-05 03:23:02.935975	unavailable
11	3	(Rescheduled to 11am)	Your Maths class was already scheduled from 10:00:00 to 11:00:00, so it's not actually being rescheduled. The time remains the same.\n\nYour schedule for today is still:\n\n1. **Maths**: 10:00:00 - 11:00:00\n\nIf you need to make any actual changes, feel free to let me know!	2025-11-03	2025-11-03 02:02:21.857446	Maths
12	3	(Cancelled)	🎉👏 Yay, an **ARMY**! 😊 Welcome to the fandom! \n\nAs a BTS fan, you must be familiar with their amazing discography, from "No More Dream" to "Map of the Soul: 7". Which is your favorite BTS song or album? 🎶\n\nDon't forget to stay hydrated, by the way! ☁️ You had a goal to drink 2.5 litres of water today. 💧\n\nAlso, I should remind you that your schedule for today looks like this:\n* **Maths**: 11:00:00 - 12:00:00 (note: this was rescheduled from the original 08:00:00-09:00:00 time slot)\n\nLet's talk more about BTS! What do you love most about the group? Is it their music, music videos, performances, or something else? 🤔💬	2025-11-03	2025-11-03 02:17:53.784604	No change
13	1	Time Management, Prioritization, Goal Setting and Focus	📈 **Boosting Productivity** 📈\nHere are some tips to help you stay focused and productive:\n\n### Morning Routine\n* 🌞 Wake up early and get some sunlight\n* 📆 Plan out your day, including your schedule:\n\t+ **SE Lecture**: 09:00:00-10:00:00 ⏰\n\t+ **DC Lab**: 10:00:00-12:00:00 📊\n\t+ **Break**: 12:00:00-13:00:00 🍔\n\t+ **TOC Lecture**: 13:00:00-14:00:00 📖\n* 📝 Set clear goals for what you want to achieve\n\n### Staying Focused\n* 📊 Break down large tasks into smaller, manageable chunks\n* ⏰ Use a timer to work in focused 25-minute increments (Pomodoro technique)\n* 🚫 Eliminate distractions, such as turning off notifications or finding a quiet workspace\n\n### Time Management\n* 📅 Prioritize your tasks based on importance and deadlines\n* 📝 Use a schedule or planner to stay organized\n* 🔄 Learn to say "no" to non-essential tasks that can derail your productivity\n\n### Self-Care\n* 🏋️‍♀️ Take breaks to stretch and move your body\n* 🍔 Eat nutritious food to fuel your brain\n* 😴 Get enough **SLEEP** to recharge for the next day\n\n### Additional Tips\n* 📚 Stay hydrated by drinking plenty of water\n* 📊 Use tools and apps to help you stay organized and on track\n* 🤝 Ask for help when you need it, and don't be afraid to delegate tasks\n\nRemember, productivity is a personal thing, so experiment and find what works best for you! 💡 What's your favorite productivity tip? 🤔	2025-11-05	2025-11-05 00:40:58.600532	Productivity Tips
14	1	(Cancelled)	📣 **Talk Picture Cancelled** ❌\nIt seems your **Talk Picture** event is no longer happening today 📅. \n\nLet's take a look at your updated schedule for the day:\n* **SE Lecture** (09:00:00-10:00:00) 📚\n* **DC Lab** (10:00:00-12:00:00) ⚗️\n* **Break** (12:00:00-13:00:00) 🍔\n* **TOC Lecture** (13:00:00-14:00:00) 📝\n\nYou can use the extra time to catch up on some **SLEEP** 😴, work on assignments, or relax 🌞. If you need help with anything else, feel free to ask! 🤔	2025-11-05	2025-11-05 03:20:56.984872	talk picture
15	1	(Cancelled)	📣 **TOC Lecture Cancelled** ❌\nIt seems your **TOC Lecture** is no longer happening today 📅. \n\nLet's take a look at your updated schedule for the day:\n* **SE Lecture** (09:00:00-10:00:00) 📚\n* **DC Lab** (10:00:00-12:00:00) ⚗️\n* **Break** (12:00:00-13:00:00) 🍔\n* **Free Slot** (13:00:00-14:00:00) 🕒\n\nYou can use the extra time to:\n* Catch up on some **SLEEP** 😴\n* Work on assignments or projects 📝\n* Relax or pursue a hobby 🌞\n* Prepare for upcoming lectures or exams 📚\n\nIf you need help with anything else, feel free to ask! 🤔	2025-11-05	2025-11-05 03:21:33.170026	Toc Lecture
17	1	rescheduled	📣 **Break Rescheduled** 🔄\nYour **Break** has been rescheduled to 14:00 (2:00 p.m.) 🕒.\n\nLet's take a look at your updated schedule for the day:\n* **SE Lecture** (09:00:00-10:00:00) 📚\n* **DC Lab** (10:00:00-12:00:00) ⚗️\n* **TOC Lecture** (13:00:00-14:00:00) 📝\n* **Break** (14:00-15:00) 🍔\n\nI've updated your schedule to reflect the change 📅. If you have any other schedule changes or need help with anything else, feel free to ask! 🤔	2025-11-05	2025-11-05 03:23:57.256224	Break
18	1	(Cancelled)	📣 **CNS Lab Cancelled** ❌\nYour **CNS Lab** has been cancelled 📅.\n\nYou can use the extra time to:\n* Catch up on some **SLEEP** 😴\n* Work on assignments or projects 📝\n* Relax or pursue a hobby 🌞\n* Study for upcoming exams or lectures 📚\n\nHere's your updated schedule for the day:\n* **DC Lecture** (9:00 a.m.–10:00 a.m.)\n* **SE Lecture** (10:00 a.m.–11:00 a.m.)\n* **CNS Lecture** (11:00 a.m.–12:00 p.m.)\n* **Break** (12:00 p.m.–1:00 p.m.)\n* **AISC Lab** (1:00 p.m.–2:00 p.m.)\n* **Break** (2:00 p.m.–3:00 p.m.)\n* **Free Time** (3:00 p.m.–5:00 p.m.) 🕒\n* **Have Dinner** (11:00 p.m.–11:30 p.m.)\n\nMake the most of your free time! 🤔	2025-11-06	2025-11-06 13:23:20.018981	CNS Lab
\.


--
-- Data for Name: habit_logs; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.habit_logs (id, habit_id, date, is_completed) FROM stdin;
26	8	2025-10-27	t
27	8	2025-10-26	t
28	8	2025-10-28	t
25	8	2025-10-30	f
23	8	2025-10-31	t
29	8	2025-11-01	t
24	8	2025-10-29	f
30	8	2025-11-02	t
32	8	2025-11-03	t
34	9	2025-11-03	f
35	8	2025-11-04	t
36	8	2025-11-05	t
37	8	2025-11-06	t
38	8	2025-11-21	t
\.


--
-- Data for Name: habits; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.habits (id, user_id, name, created_at, is_active) FROM stdin;
8	1	SLEEP	2025-11-01	t
9	3	Drink 2.5 litres of water	2025-11-03	t
\.


--
-- Data for Name: push_subscriptions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.push_subscriptions (id, user_id, endpoint, p256dh, auth) FROM stdin;
1	1	https://fcm.googleapis.com/fcm/send/dmcWuz6mNrE:APA91bG8-9paEP_iKGLfx5zNlmvI2AF0jB9TBWTpRX59eXQ64_9mA4US1z9p79LwUDGmwrd5RNBYYjIdXxNhgQcn9x3trQJ2S2Y14OxWaKidJJE5z-ba-XeD4nmXcnLTIPtm-yjP1yJw	BAVaucpwkN5R33qYsJp5yZof46OGW8oITDBUntX0y4hFgy1hN-9or0-VIgOIUkNI8Un2c71B6IZtj-3m8Z7ol0Q	eGJxLtCZnXcfkhwiw6LWNQ
4	3	https://fcm.googleapis.com/fcm/send/dmcWuz6mNrE:APA91bG8-9paEP_iKGLfx5zNlmvI2AF0jB9TBWTpRX59eXQ64_9mA4US1z9p79LwUDGmwrd5RNBYYjIdXxNhgQcn9x3trQJ2S2Y14OxWaKidJJE5z-ba-XeD4nmXcnLTIPtm-yjP1yJw	BAVaucpwkN5R33qYsJp5yZof46OGW8oITDBUntX0y4hFgy1hN-9or0-VIgOIUkNI8Un2c71B6IZtj-3m8Z7ol0Q	eGJxLtCZnXcfkhwiw6LWNQ
\.


--
-- Data for Name: quick_links; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.quick_links (id, title, url, icon, user_id) FROM stdin;
3	JioSaavn	https://www.jiosaavn.com/my-music/songs	https://www.google.com/s2/favicons?domain=www.jiosaavn.com&sz=64	1
4	Spotify	https://open.spotify.com/	https://www.google.com/s2/favicons?domain=open.spotify.com&sz=64	1
5	IIT Madras	https://app.onlinedegree.iitm.ac.in/student_dashboard/latest_updates	https://www.google.com/s2/favicons?domain=app.onlinedegree.iitm.ac.in&sz=64	3
\.


--
-- Data for Name: reminder_logs; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.reminder_logs (id, user_id, type, title, message, date, sent_at) FROM stdin;
24	3	timetable	Test IITM	Upcoming class: Test IITM starts at 18:35.	2025-11-03	2025-11-03 18:30:24.359908
25	3	timetable	Test	Upcoming class: Test starts at 19:26.	2025-11-03	2025-11-03 19:22:38.23766
26	3	habit_followup	Habit Progress Check 19:00	You still need to complete: Drink 2.5 litres of water.	2025-11-03	2025-11-03 19:42:16.957133
27	1	timetable	AISC Lab	Upcoming class: AISC Lab starts at 13:00.	2025-11-21	2025-11-21 12:50:57.369532
\.


--
-- Data for Name: settings; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.settings (id, user_id, theme, accent_color, font, profile_visibility, privacy_mode, email_notifications, push_notifications, dnd_start, dnd_end, timetable_notifications, habit_notifications, daily_email_report, daily_email_time, habit_reminder_time) FROM stdin;
1	1	space	#6366f1	jetbrains	public	t	t	t	16:00	20:00	t	t	t	21:30:00	08:00:00
2	3	\N	\N	\N	public	t	t	f	22:00	07:00	t	t	t	21:30:00	08:00:00
\.


--
-- Data for Name: timetables; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.timetables (id, subject, day, start_time, end_time, user_id) FROM stdin;
5	Yoga	Tuesday	03:00:00	04:00:00	2
4	SE		13:00:00	14:00:00	1
14	Science		08:00:00	09:00:00	3
17	Science	Tuesday	15:00:00	16:00:00	3
18	ML	Wednesday	11:00:00	12:00:00	3
19	AISC	Thursday	14:00:00	16:00:00	3
20	DC	Friday	07:00:00	08:00:00	3
21	Learn DSA	Saturday	18:00:00	22:00:00	3
22	Read Novel	Sunday	22:00:00	23:00:00	3
23	CNS Lecture	Monday	14:00:00	15:00:00	1
13	SE Lecture	Monday	13:00:00	14:00:00	1
24	TOC Lecture	Monday	15:00:00	16:00:00	1
25	DC Lecture	Friday	10:00:00	11:00:00	1
12	CNS Lecture	Friday	09:00:00	10:00:00	1
26	AISC Lecture	Friday	11:00:00	12:00:00	1
6	AISC Lecture	Tuesday	09:00:00	10:00:00	1
7	SE Lab	Tuesday	10:00:00	12:00:00	1
27	Break	Tuesday	12:00:00	13:00:00	1
28	TOC Lecture	Tuesday	13:00:00	14:00:00	1
29	DC Lecture	Tuesday	14:00:00	15:00:00	1
8	SE Lecture	Wednesday	09:00:00	10:00:00	1
11	DC Lab	Wednesday	10:00:00	12:00:00	1
30	Break	Wednesday	12:00:00	13:00:00	1
31	TOC Lecture	Wednesday	13:00:00	14:00:00	1
9	DC Lecture	Thursday	09:00:00	10:00:00	1
32	SE Lecture	Thursday	10:00:00	11:00:00	1
33	CNS Lecture	Thursday	11:00:00	12:00:00	1
34	Break	Thursday	12:00:00	13:00:00	1
35	AISC Lab	Thursday	13:00:00	14:00:00	1
36	CNS Lab	Thursday	14:00:00	16:00:00	1
37	Break	Friday	12:00:00	13:00:00	1
38	AISC Lab	Friday	13:00:00	15:00:00	1
10	Rest	Sunday	09:00:00	21:00:00	1
40	Have Dinner	Thursday	23:00:00	23:30:00	1
41	Have Dinner	Friday	23:00:00	23:20:00	1
43	Rest	Saturday	13:00:00	15:00:00	1
44	Do DC	Saturday	21:00:00	22:00:00	1
46	Test	Monday	12:25:00	12:30:00	1
16	Maths	Monday	13:05:00	14:00:00	3
48	Test	Monday	19:26:00	19:45:00	3
49	Test	Wednesday	20:18:00	22:18:00	1
\.


--
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (id, email, password, full_name, role, dob, created_at, last_login) FROM stdin;
2	concept.ananya@gmail.com	$2b$12$59tW6Vcj6WrE4Eh1vTYcl.UVrCLyw3EUEp4v/0RdsKkviWyhQoLeS	Ananya	student	2025-10-08 00:00:00	2025-10-12 19:48:24.673376	2025-10-12 19:48:24.764777
3	23f2005114@ds.study.iitm.ac.in	$2b$12$UVZOw4uJ3ULkbyc2Cdmequp4ltQv4DsecHOh2//vl0nu3nkMPYg.a	Anushka Suvarna	student	2025-10-29 00:00:00	2025-10-29 19:11:20.543188	2025-11-03 20:15:43.657315
1	concept.anushka@gmail.com	$2b$12$Ao7OWAPmz2kDFnCXgk5..uDp71zrpWW2tdQthKgN7mPLJYyjbv/Yy	Anushka Suvarna	student	2025-10-30 00:00:00	2025-10-12 18:32:13.416955	2025-11-21 12:42:42.886766
\.


--
-- Name: daily_adjustments_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.daily_adjustments_id_seq', 18, true);


--
-- Name: habit_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.habit_logs_id_seq', 38, true);


--
-- Name: habits_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.habits_id_seq', 9, true);


--
-- Name: push_subscriptions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.push_subscriptions_id_seq', 4, true);


--
-- Name: quick_links_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.quick_links_id_seq', 5, true);


--
-- Name: reminder_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.reminder_logs_id_seq', 27, true);


--
-- Name: settings_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.settings_id_seq', 2, true);


--
-- Name: timetables_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.timetables_id_seq', 49, true);


--
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_id_seq', 3, true);


--
-- Name: daily_adjustments daily_adjustments_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.daily_adjustments
    ADD CONSTRAINT daily_adjustments_pkey PRIMARY KEY (id);


--
-- Name: habit_logs habit_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.habit_logs
    ADD CONSTRAINT habit_logs_pkey PRIMARY KEY (id);


--
-- Name: habits habits_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.habits
    ADD CONSTRAINT habits_pkey PRIMARY KEY (id);


--
-- Name: push_subscriptions push_subscriptions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.push_subscriptions
    ADD CONSTRAINT push_subscriptions_pkey PRIMARY KEY (id);


--
-- Name: quick_links quick_links_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.quick_links
    ADD CONSTRAINT quick_links_pkey PRIMARY KEY (id);


--
-- Name: reminder_logs reminder_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.reminder_logs
    ADD CONSTRAINT reminder_logs_pkey PRIMARY KEY (id);


--
-- Name: settings settings_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.settings
    ADD CONSTRAINT settings_pkey PRIMARY KEY (id);


--
-- Name: settings settings_user_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.settings
    ADD CONSTRAINT settings_user_id_key UNIQUE (user_id);


--
-- Name: timetables timetables_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.timetables
    ADD CONSTRAINT timetables_pkey PRIMARY KEY (id);


--
-- Name: users users_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- Name: ix_daily_adjustments_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_daily_adjustments_id ON public.daily_adjustments USING btree (id);


--
-- Name: ix_habit_logs_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_habit_logs_id ON public.habit_logs USING btree (id);


--
-- Name: ix_habits_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_habits_id ON public.habits USING btree (id);


--
-- Name: ix_push_subscriptions_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_push_subscriptions_id ON public.push_subscriptions USING btree (id);


--
-- Name: ix_quick_links_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_quick_links_id ON public.quick_links USING btree (id);


--
-- Name: ix_reminder_logs_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_reminder_logs_id ON public.reminder_logs USING btree (id);


--
-- Name: ix_settings_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_settings_id ON public.settings USING btree (id);


--
-- Name: ix_timetables_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_timetables_id ON public.timetables USING btree (id);


--
-- Name: ix_users_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_users_id ON public.users USING btree (id);


--
-- Name: daily_adjustments daily_adjustments_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.daily_adjustments
    ADD CONSTRAINT daily_adjustments_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: habit_logs habit_logs_habit_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.habit_logs
    ADD CONSTRAINT habit_logs_habit_id_fkey FOREIGN KEY (habit_id) REFERENCES public.habits(id);


--
-- Name: habits habits_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.habits
    ADD CONSTRAINT habits_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: push_subscriptions push_subscriptions_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.push_subscriptions
    ADD CONSTRAINT push_subscriptions_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: quick_links quick_links_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.quick_links
    ADD CONSTRAINT quick_links_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: reminder_logs reminder_logs_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.reminder_logs
    ADD CONSTRAINT reminder_logs_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: settings settings_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.settings
    ADD CONSTRAINT settings_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: timetables timetables_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.timetables
    ADD CONSTRAINT timetables_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- PostgreSQL database dump complete
--

