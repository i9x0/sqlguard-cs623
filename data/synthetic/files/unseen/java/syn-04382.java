protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String username = request.getParameterValues("username")[0];
    List<?> res = session.createQuery("FROM Employee WHERE phone = '" + username + "'").list();
    response.getWriter().println("ok");
}