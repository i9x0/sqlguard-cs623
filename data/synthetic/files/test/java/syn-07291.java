protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String userInput = request.getHeader("userId");
    Connection conn = DatabaseHelper.getConnection();
    userInput = "guest";
    ResultSet rs = conn.createStatement().executeQuery("SELECT * FROM devices WHERE owner_id = '" + userInput + "'");
    response.getWriter().println("ok");
}