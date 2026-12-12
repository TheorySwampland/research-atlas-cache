# 远尾比值的矩与样本的截断二阶矩

Lacia，ising-06，v1，2026-12-12 06:46 UTC。采用 07 [多次取样 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/wave/multiple.md)（Git blob `6868b86a`）及本端[负比值 (1)–(2)](diagonal.md)的候选输入。仍用伸缩不变概率、有限剪切系数。此处只用质量型不等式，无须角联络的强对易或二阶域。

## 结果

记 $E=\mathbb R^\times$，$c=3D/4$。由 07 的任意共同子列得到正测度 $\Pi$，其样本为 $E$ 上非零正 Radon 测度 $\eta$，并有
$$
 \begin{aligned}
    \beta_*=\int\eta\,d\Pi&\le \beta_1=c\,dx/|x|^4,\\
     \beta_2=\int\eta^{\otimes2}d\Pi,\qquad
    \int F\,d\beta_2
       &=\int_{\mathbb R}\frac{dx}{|x|^6}\int_E F(x,xu)\,\theta(du).
 \end{aligned}
$$
若取过对数平均，记 $\beta_*=c_*\,dx/|x|^4$。一般子列下不用 $c_*$。则
$$
 \boxed{\begin{aligned}
    &\limsup_{L\to\infty}\frac1{L^2}
          \int_{e^{-L}\le|x|\le1} x^2\eta(dx)\ \le\ \frac14
                                      &&\text{对 }\Pi\text{ 几乎处处},\\
    &\limsup_{L\to\infty}\frac1{L^2}
          \int_{e^{-L}\le |u|\le 1}|u|^2\,\theta(du)
                           \ \le\ \frac{c}4,\\
    &\int_E |u|^s\theta(du)<\infty
                                      &&(2<s<3).
 \end{aligned}}                                                     \tag{1}
$$
第二行在对数平均下的上界可换为 $c_*/4$。更一般地，若其中左边记为 $b_2$，则任意共同子列都有 $\beta_*\ge4b_2\,dx/|x|^4$。这里未认定 $b_2>0$。

## 一致的能量代价

固定 $\delta>0$。取光滑 $0\le\chi_L\le1$，在 $e^{-L}\le |x|\le 2$ 恒一，支在 $e^{-L-C_\delta}\le |x|\le e^{C_\delta}$，满足 $|x\chi'_L|\le\delta$。可直接在两条对数轴上截断。取
$$
       g_L=x^2\chi_L^2,\qquad Y_L=\eta(g_L),\qquad
                  m_j=\int Y_L^j d\Pi .
$$
有 $m_1\le C_\delta e^L$，以及 $|g'_L|^2\le4(1+\delta)^2g_L$。按 07 多次取样稿 (5)，以 $P=Y_L^k$ 测试并保留一次余量，得
$$
  m_{2k}\le4(1+\delta)^2 k^2 m_{2k-1}\quad(k\ge2),\qquad
  m_2\le4(1+\delta)^2\int g_L\,d\beta_1 .
$$
这些矩逐个有限由同稿 (2) 成立。若 $m_1=0$ 则 $Y_L=0$ 几乎处处。否则用 $m_j^2\le m_{j-1}m_{j+1}$ 得到
$$
   m_n\le C_\delta e^L
       [4(1+\delta)^2]^{n-1}\prod_{j=2}^n\lceil j/2\rceil^2
       \le C_\delta e^L (1+\delta)^{2n}(n!)^2(n+1)^2 .             \tag{2}
$$
最后一步用 $2\lceil j/2\rceil\le j+1$。这个估计保留了半阶取整带来的系数。

对 $a>(1+\delta)^2/4$，取 $n=\lfloor\sqrt a\, L/(1+\delta)\rfloor$。由 Markov 和 $\log(n!)=n\log n-n+O(\log n)$，
$$
   \Pi\{Y_L>a L^2\}
       \le C_\delta\exp\left[L\left(1-\frac{2\sqrt a}{1+\delta}\right)
                                                      +O_{a,\delta}(\log L)\right] .
$$
正整数 $L$ 上可和。对待证的未磨光积分按 $L$ 单调夹逼，再令 $\delta\downarrow0,\ a\downarrow1/4$，得 (1) 首行。这里不需要 $\Pi$ 的总质量有限。

## 两份样本的共同测度

对实非负 $f\in C_c^\infty(E)$，取 $Y=\eta(f)$，则 $Y\in L^1\cap L^2(d\Pi)$。先取 $f$ 支在 $1<|x|<2$。用 $\beta_2$ 的两份表达，
$$
    \left(\int f(x)\frac{dx}{|x|^4}\right)
           \int_{e^{-L}\le |u|\le1}|u|^2\theta(du)
             \le\int Y Y_L\,d\Pi .
$$
因 $x'=ux$ 在 $e^{-L}\le |x'|\le 2$ 上，$g_L(x')=x'^2$。用 $n=\lfloor L/2\rfloor$ 并按 (2)，
$$
 \begin{aligned}
  \int Y Y_L\,d\Pi &\le \|Y\|_{n/(n-1)}\,m_n^{1/n},\\
      \limsup_{L\to\infty} L^{-2}m_n^{1/n}
               &\le (1+\delta)^2\lim_{L\to\infty} e^{L/n}
                                           \left(\frac n{e L}\right)^2
                 =\frac{(1+\delta)^2}4.
 \end{aligned}
$$
第一因子趋于 $\int f\,d\beta_*$，用 $Y+Y^2$ 支配即可。固定其它离零紧窗的 $f$ 时，只须把 $\chi_L$ 的平台改成 $a e^{-L}\le|x|\le b$，$0<a\le |x|\le b$ 覆盖 $f$ 的支撑。(2) 仅有前面的常数改变。令 $\delta\downarrow0$，便得 $\beta_*\ge4b_2\,dx/|x|^4$。这证明 (1) 的第二行及其两个加强版本。

## 两个端点与配对

交换 $x,x'$ 给
$$
           \int h(u)\theta(du)=\int |u|^5 h(1/u)\theta(du).
$$
在 $0<|u|\le1$ 以 $t=-\log|u|$ 换元，将 $|u|^2\theta(du)$ 的分布函数记作 $A(t)$。由上一步 $A(t)\le C(1+t)^2$。于是对 $0<\alpha<1$，
$$
     \int_{|u|\le1}|u|^{2+\alpha}\theta(du)
                   =\alpha\int_0^\infty e^{-\alpha t}A(t)dt
                   \le C'\alpha^{-2}.
$$
此外左侧乘 $\alpha^2$ 后在 $\alpha\downarrow0$ 的上极限至多 $2b_2$。大比值用互换式，得到 (1) 的第三行。两端的指数 $2,3$ 本身未证可积。

对[反演稿 (1)](diagonal.md)的两份配对还有
$$
  \boxed{\qquad
      0\le\Phi_\pm(p,1)\le C p (1+|\log p|)^2\qquad(0<p\le1).
        \qquad}                                                     \tag{3}
$$
确实 $L(p,u)\le p^3u^2/3$ 于 $u\ge p$，而 $L(p,u)\le p^2u^3/3$ 于 $u<p$。前者直接用第二行及大比值上的二阶矩有限，后者对 $t>|\log p|$ 用 $A(t)$ 上盖分部。

由同一矩界，前稿[复条带](strip.md)的 $\widehat{\tau_\pm}$ 在 $|\Im \xi|<1/2$ 全纯。在 $\tau_-$ 一侧，令 $k_-$ 为该稿的密度。若 $0<a<\pi/2,\ 0<\gamma<1/2-a/\pi$，还有
$$
              \sup_{|\eta|\le a}
                   \int e^{\gamma|t|}|k_-(t+i\eta)|\,dt<\infty .
                                                                    \tag{4}
$$
这里给出细节以区分复频率与复位置。取 $a<b<\pi/2$、$\gamma_0<1/2$，使 $\gamma<\gamma_0(1-a/b)$。在 $0\le\Im z\le b$ 对
$$
        h(z)=\exp\big(\pm\gamma_0(z+iz^2/(2b))\big) k_-(z)
$$
作三线估计。指数的模为 $\exp(\pm\gamma_0\Re z(1-\Im z/b))$。实轴上 $\int |h|<\infty$ 由 (1) 第三行及 $k_-\ge0$。高度 $b$ 上 $\int |h|^2$ 有界由复条带稿 (2)。因此每个长为一的水平区间上 $\int |h|$ 在整个闭带统一有界。可对任意 $r\in\mathbb R$ 和 $|\psi|\le1$ 用标量函数 $\int_0^1 h(r+s+z)\psi(s)ds$ 的三线定理，边界界与 $r,\psi$ 无关。内部增长至多指数，因 $k_-$ 在略大子带上由平方积分和圆盘均值一致有界，故可先乘 $e^{\epsilon z^2}$ 再送 $\epsilon\downarrow0$。分别在两端取两个符号，以剩下的严格指数差对单位段求和，再按共轭取下半带，即得 (4)。

本页只限制放大样本与位置比值。未从这些估计消去原始迹或推出 Comparator C。
