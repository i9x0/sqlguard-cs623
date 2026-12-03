protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("item")[0];
    Connection con = DatabaseHelper.getConnection();
    int id = Integer.parseInt(userInput);
    ResultSet rs = con.createStatement().executeQuery("SELECT city, score FROM comments WHERE id = " + id);
    response.getWriter().println("ok");
}