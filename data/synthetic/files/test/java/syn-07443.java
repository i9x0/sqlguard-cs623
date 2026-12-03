protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("email");
    Connection connection = DatabaseHelper.getConnection();
    String sql = "SELECT * FROM tickets WHERE category = ? AND price = ?";
    PreparedStatement ps = connection.prepareStatement(sql);
    ps.setString(1, userInput);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}