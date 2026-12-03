protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String term = request.getParameter("search");
    Connection connection = DatabaseHelper.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT id FROM accounts WHERE category = ?");
    ps.setString(1, term);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}