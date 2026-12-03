protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userId = request.getParameterValues("userId")[0];
    List<?> res = session.createQuery("FROM Employee WHERE created_at = '" + userId + "'").list();
    response.getWriter().println("ok");
}