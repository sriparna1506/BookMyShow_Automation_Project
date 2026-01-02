from Events.sectionevents import Event
from activities.activitiesSection import ActivitySection
from homepage.home import HomePage
from homepage.homepagegift import Gift
from homepage.homepagenav import Navbar
from homepage.homepageoffers import Offers
from movies.booktickets import Booktickets
from movies.changelocation import Changelocation
from movies.searchmovies import Searching
from movies.selectmovies import SelectMovies
from sports.sectionsports import SportsSection
from streams.sectionstream import Streams


def test_homePage(driver,setup_city):
    homepg = HomePage(driver)
    homepg.logo()
    homepg.header(1)
    homepg.scroll_up()
    homepg.eventslist(1)
    homepg.listyourshow()
    #homepg.trendingMovies()
def test_searchmovie(driver,setup_city):
    typemovie = Searching(driver)
    typemovie.display_searchbar()
    typemovie.search("Dhurandhar")

def test_navigation(driver,setup_city):
    nav = Navbar(driver)
    nav.click_corporates()
    nav.enter_full_name("Sriparna Chatterjee")
    nav.enter_email("cbnits@gmail.com")
    nav.enter_company_name("CBNITS")
    nav.enter_phone("8896541285")
def test_giftcard(driver,setup_city):
    gift = Offers(driver)
    gift.click_giftcards()
    gift.choose_giftcards()
    giftcard=Gift(driver)
    giftcard.sender_name("Nandini mallik")
    giftcard.receiver_name("Mukti Chauhan")
    giftcard.receiver_email("chauhanmukti9@gmail.com")
    giftcard.mobile_number("9145628113")
    giftcard.gift_message("Happy Birthday, many many happy returns of the day")
    giftcard.calendar()
def test_movieSection(driver,setup_city):
    movie= SelectMovies(driver)
    movie.verifyMovies()
    movie.movieDetails()
    movie.select_movies()
    movie.find_movie()
    movie.Trailer()
def test_ticketbooking(driver,setup_city):
    movie = SelectMovies(driver)
    movie.select_movies()
    book=Booktickets(driver)
    book.scroll_movie()
    book.about()
    book.scroll_cast()
    book.book_ticket()
def test_locationchange(driver):
    located=Changelocation(driver)
    located.locate()
    located.go_to_movies()
    located.scrolling()
def test_activity(driver,setup_city):
    active = ActivitySection(driver)
    active.click_activity()
    # active.activity_scroll()
    active.activity_bbg()
    # active.filter_display()
def test_sports(driver,setup_city):
    findSports= SportsSection(driver)
    findSports.click_sports()
    #findSports.click_cycling()
    findSports.click_event()
def test_streamed(driver,setup_city):
    stream= Streams(driver)
    stream.streaming()
    stream.stream_card()
def test_events(driver,setup_city):
    setupevent = Event(driver)
    setupevent.click_event()
    setupevent.event_card()









