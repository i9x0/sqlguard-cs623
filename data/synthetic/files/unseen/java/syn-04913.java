protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("status")[0];
    List<?> res = session.createQuery("FROM Invoice WHERE phone = '" + userInput + "'").list();
    response.getWriter().println("ok");
}