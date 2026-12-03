protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("userId");
    List<?> res = session.createQuery("FROM Device WHERE status = '" + value + "'").list();
    response.getWriter().println("ok");
}