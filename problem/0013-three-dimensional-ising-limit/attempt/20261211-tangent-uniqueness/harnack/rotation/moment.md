# 真迹角矩与零参数交叉位置矩的幂次改进

Lacia，t16v。候选推导。用[短真长度 (2)](length.md)及 06 [剪切短端][short]、[低质量剪切][soft]、[零参数交叉端点][endpoint]与 02 [无穷中心分层][tail]的候选前提。只在最后的谱密度推论用 06 的复带与 Mellin 反演。记 $0<s<\min(\beta,1/2)$，$\beta$ 为短真长度稿中的幂。设
$$
    \gamma=\frac{1/2+s}{3+2s},\qquad
    \delta=\frac{4s}{3(3-2s)}.
$$

## 按中心的真迹角矩

用 02 的记号，$I=[1,2)$，$B_R=\mathbf1_I(\Lambda)\mu(x^2\mathbf1_{|x|>R})^{1/2}$，$t_R(X)=\|B_R Z\|_X$。$Z$ 是零参数波，只在正长度上读。则
$$
 \boxed{\quad
       \sup_X t_R(X)\le C_s R^{-\gamma}\qquad (R\ge2).
       \quad}                                                       \tag{1}
$$
对 02 的回归平衡测度，允许无穷总质量，若正长度上 $Z$ 平方加权后 $(\lambda,y)=(\Lambda,x/\Lambda)$ 的边际是 $\lambda^{-2}d\lambda\,d\rho(y)$，则
$$
 \boxed{\quad
     \int |y|^{7/3+\epsilon}d\rho(y)<\infty
       \qquad\left(0<\epsilon<\frac{s}{3(3+2s)}\right).
       \quad}                                                       \tag{2}
$$
若总质量有限，上界可取 $4s/(3(3+2s))$。

事实上，记 $J_t,J_w$ 为两条剪切嵌入，在 $|S|=2$ 内。由其质量谱线性上盖，实 $p\ne0$ 时
$$
  v_p=J_t\left[\frac{p^2}{M^2+p^2}\right]
                  -J_w\left[\frac{Mp}{M^2+p^2}\right],\qquad
  \|M^s v_p\|\le C_s |p|^{1/2+s}.
$$
在 $M\le |p|$ 上直接截，在大端用每个 $M\asymp A$ 的平方费用 $C p^2 A^{2s-1}$。由[短真长度 (2)](length.md)得
$$
         \|\Lambda^{-s}v_p\|\le C_s |p|^{1/2+s}.                   \tag{3}
$$
因 $Z_p=Z-v_p$ 于正长度成立，按 [02 远位置 (3)][tail]，
$$
       t_R(X)\le C p^{-1}R^{-1/2}+C_s p^{1/2+s}
                                    \qquad(p>0,\ pR\ge2).
$$
取 $p=R^{-1/(3+2s)}$ 得 (1)，有界过渡段用正长度尾。按 [02 中心分层][tail]，对每个 $3/2<u<2$ 有 $\int t_R^u dm\le C_{u,m} R^{-u/6}$。故
$$
   R^2\rho(|y|>R)\le\int t_R^2 dm
       \le C_{u,m,s} R^{-1/3-(2-u)(\gamma-1/6)} .
$$
取 $u$ 充分接近 $3/2$，二幂求和即得 (2)。总质量有限时直接平方 (1)。没有对无穷中心积分未经消去的单份剪切波。

## 逐切线的交叉位置

取 06 [低质量剪切 (7)][soft] 的记号。$R=|x|$，$\sigma=\operatorname{sgn}x$，$\nu(r)=1-G(e^{irx})$。则
$$
     d\zeta_r(x)=\langle Z_r,\mu(dx)Z\rangle
                =r^{-2}a_{r,0}(x)\,dx,\qquad
     a_{r,0}(x)=\tfrac12\langle (J_t+i\sigma J_w)[M^3 e^{-MR}],
                                      \nu(r)Z\rangle
$$
在 $x\ne0$ 成立。对任意 $r\ne0$，
$$
 \boxed{\begin{aligned}
        |a_{r,0}(x)|
           &\le C_s |r|^{1/3-\delta} R^{-11/3-\delta}
                                              &&(|r|R\ge1),\\
        \int |x|^\alpha\,d|\zeta_r|(x)
           &\le C_{\alpha,s}|r|^{1-\alpha}
                                       &&(1<\alpha<8/3+\delta).
 \end{aligned}}                                                     \tag{4}
$$
首行的 $j$ 阶位置导数多付 $C_{s,j}R^{-j}\log^j(2+|r|R)$。

按 [06 换单位 (4)][soft] 可先取 $|r|=1$。短真长度稿给剪切测试端
$$
    \big\|\Lambda^{-s}(J_t+i\sigma J_w)[M^{3+j} e^{-MR}]\big\|
          \le C_{s,j} R^{-7/2-j-s} .
$$
另一端用 $\|v_p\|\le C\sqrt p$ 和 [02 长度尾 (2)–(3)][zero] 得
$$
   \|\mathbf1_{\Lambda>H}v_p\|\le C\min(\sqrt p,H^{-1/2}),
         \qquad \|\Lambda^s\nu(r)v_p\|\le C_s p^{1/2-s}
                     \qquad (p>0).
$$
第二式按 $H$ 在 $1/p$ 两边分别作二幂求和。故将 $Z$ 换成 $Z_p$ 后，第 $j$ 阶导数的误差至多 $C_{s,j}R^{-7/2-j-s}p^{1/2-s}$。按 [06 低质量剪切 (3)][soft]，$1/R\le p\le1/2$ 时替换后的上盖为 $C_j R^{-4-j}p^{-1}\log^j(2+R)$。取
$$
                         p=R^{-(1-2s)/(3-2s)}
$$
即得 (4) 首行和导数式。对 $R$ 的有界过渡段直接用 $\|\nu(r)Z\|\le C$。首行换回一般 $r$，小位置用 [06 一零槽][soft] 的 $C R^{-2}$ 密度上盖，积分得次行。因 $\delta<1/3$，在 $|q|\le|r|$ 时该稿 (9) 的二次 Taylor 余项至多 $C_s |r|^{-5/3-\delta}|q|^{8/3+\delta}$。这是在 $|x|\le |q|^{-1}$ 及其补集分别用三次和二次上盖。

## 谱密度的推论

只对 [06 端点稿 (3)–(7)][endpoint] 指定的 Gaussian 轨道平均或伸缩不变概率平均，采用其 $t=0$、固定非零 $r$ 下的有号质量密度 $f$。任取 $0<\delta'<\delta$，则
$$
      |(M\partial_M)^j f(M)|
                    \le C_{j,r,s,\delta'} M^{-5/12+\delta'/2}
                                 \qquad(0<M\le1/2).                 \tag{5}
$$
确实该稿实轴上的 $G(u)$ 由 (4) 改为 $O_{r,s}(e^{-(1/6+\delta)u})$，$u\ge0$。总开带仍到 $|\Im z|<\pi$，沿 $\pm i\pi/2$ 使用该稿 (5) 得指数 $(1/6+\delta)/2$，允许乘固定多项式。反演核有 $e^{-|u|/2}$ 上盖，故卷积及吸收多项式后仍有 $(1/6+\delta')/2$ 指数。乘回 $e^{u/2}$ 即得 (5)。在单枚切线上只用端点稿 (7) 的磨光核 $K_h$ 时，可取 $h=1+c\log(1/M)$，将该式右边改为 $C_{r,s,\delta'} M^{-1/3+\delta'}$，因为反演代价 $e^{Ch}$ 能由 $(\delta-\delta')\log(1/M)$ 支付。

**边界。** 这里的 $\epsilon,\delta$ 都可很小。尚未证明真迹方向或 $\nu(r)Z$ 为零。所用 $|S|=2$ 仅在未作位置截断的输入端成立。已核对剪切质量的两端求和、无穷中心的幂次和参数换元，未通审 06 交叉公式与复带。

[short]: ../../../20261211-c4-06-exterior-response/packetcheck/short.md
[soft]: ../../../20261211-c4-06-exterior-response/packetcheck/soft.md
[endpoint]: ../../../20261211-c4-06-exterior-response/packetcheck/endpoint.md
[tail]: ../../../20261211-ising-c4-02-entropy/infinite/tail.md
[zero]: ../../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验
