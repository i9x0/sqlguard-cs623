protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = DatabaseHelper.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT score, name FROM students WHERE score IS NOT NULL");
    response.getWriter().println("ok");
}