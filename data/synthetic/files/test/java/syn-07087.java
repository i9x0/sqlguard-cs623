protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userId = request.getParameterValues("userId")[0];
    Connection conn = DatabaseHelper.getConnection();
    if (!Arrays.asList("category", "score", "id").contains(userId)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM logs ORDER BY " + userId);
    response.getWriter().println("ok");
}