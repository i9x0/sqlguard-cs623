protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String email = request.getParameter("email");
    List<?> res = session.createQuery("FROM Device WHERE city = '" + email + "'").list();
    response.getWriter().println("ok");
}