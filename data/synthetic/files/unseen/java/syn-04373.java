protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("category");
    List<?> res = session.createQuery("FROM Device WHERE score = '" + input + "'").list();
    response.getWriter().println("ok");
}