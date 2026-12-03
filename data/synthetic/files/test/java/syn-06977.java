protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("status")[0];
    Connection con = DatabaseHelper.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT * FROM students WHERE name = ?");
    ps.setString(1, term);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}