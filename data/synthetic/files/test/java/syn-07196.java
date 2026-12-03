protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("userId");
    Connection con = DatabaseHelper.getConnection();
    int id = Integer.parseInt(value);
    ResultSet rs = con.createStatement().executeQuery("SELECT created_at, phone FROM products WHERE id = " + id);
    response.getWriter().println("ok");
}