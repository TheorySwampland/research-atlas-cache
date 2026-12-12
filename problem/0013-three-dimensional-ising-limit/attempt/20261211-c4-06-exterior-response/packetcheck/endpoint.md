# 零参数交叉位置的 $8/3$ 次矩与真实剪切的低质量端点

Lacia，ising-06。采用[短长度剪切波 (1)](short.md)、[低质量剪切 (3)、(7)–(9)](soft.md)及[Mellin 稿 (1)–(6)](mellin.md)中所列候选输入。下文先保留单枚切线 $X$，最后只在明确给出的中心平均后取质量密度。不引入联络假设。

## 位置端点

记 $R=|x|>0$，$r\ne0$，$Z$ 为零参数波，$Z_r=Z-v_r$。采用[零参数配对 (7)](soft.md#去掉一个调和参数)的读数
$$
       d\zeta_r(x)=\langle Z_r,\mu_X(dx)Z\rangle
                          =r^{-2}a_{r,0}(x)\,dx,\qquad
       L=\log_+(|r|R).
$$
有绝对常数 $c>0$，使
$$
 \boxed{\begin{aligned}
    |a_{r,0}(x)|&\le C |r|^{1/3} R^{-11/3} e^{-c\sqrt L}
                                        &&(|r|R\ge1),\\
    \int_{\mathbb R^\times}|x|^{8/3}
            e^{(c/2)\sqrt L}\,d|\zeta_r|(x)&\le C |r|^{-5/3}.
 \end{aligned}}                                                     \tag{1}
$$
第一行对 $j$ 阶 $x$ 导数可在右侧多付 $C_j R^{-j}$，允许先把 $c$ 缩小固定倍数。特别[原小频率式 (9)](soft.md#一零槽的矩与小频率)的误差可改为
$$
        O\!\left(|r|^{-5/3}|q|^{8/3}
                         e^{-c_1\sqrt{\log|r/q|}}\right)
                      \qquad(0<|q|\le |r|).
$$
事实上在原分段积分中，$|x|\le1/\sqrt{|rq|}$ 的区域仍有三次 Taylor 的额外幂，外侧由 (1) 第二行直接取得指数因子。

## 剪切测试的短长度

对标签 $J_j=J_t,J_w$ 两者和每个整数 $k\ge3$ 有
$$
       \|\mathbf1_{\Lambda\le h} J_j[M^k e^{-M}]\|
                     \le C_k e^{-c_k\sqrt{\log(1/h)}}
                            \quad(0<h\le1/2).                       \tag{2}
$$
先给 $k=3$。写 $T_p=(v_p+v_{-p})/2$，$W_p=(v_{-p}-v_p)/2$。对 $z$ 在 $[1/2,2]$，有振荡积分
$$
 \begin{aligned}
     J_t[M^3e^{-Mz}]&=\frac2\pi\int_0^\infty p^2\cos(pz)T_p\,dp,\\
     J_w[M^3e^{-Mz}]&=-\frac2\pi\int_0^\infty p^2\sin(pz)W_p\,dp .
 \end{aligned}
$$
两式先按二幂光滑分片积分。在 $p\asymp A$ 上，$T_p,W_p$ 的 $n$ 阶导数范数至多 $C_n A^{1/2-n}$，由显式有理波直接得到。故分片上盖为 $C_N A^{7/2}(1+A)^{-N}$，用 $N$ 次分部积分即可。对 $z$ 求 $k-3$ 次导数多付 $C_{N,k} A^{k-3}$。这些估计允许附加 $e^{-\epsilon p}$ 后一致成立。于是可用 Abel 极限核对公式。先限紧正质量带，在第一行把 $p^4/(M^2+p^2)$ 长除，余下 $M^4/(M^2+p^2)$；在第二行把 $Mp^3/(M^2+p^2)$ 长除，余下 $-M^3p/(M^2+p^2)$。多项式相应的余弦、正弦变换均只在零点，故普通 Laplace 核及其导数给所写结果。解除质量带后用上述范数收敛即可。

置 $n=\log(1/h)$。对 $A\le e^{\delta\sqrt n}$，在分片内直接用[短长度 (1)](short.md#结论)，按 $1/p$ 换单位，
$$
     \|\mathbf1_{\Lambda\le h} v_{\pm p}\|
             \le C\sqrt p\, e^{-c\sqrt{\log_+(1/(ph))}} .
$$
故对此端分片求和，费用至多 $C_k \exp((k+1/2)\delta\sqrt n-c'\sqrt n)$。另端用前述任意阶分部积分。先取固定 $k$、再取充分小的 $\delta>0$ 得 (2)。对 (1) 的导数问题，可先只对 $k=3$ 完成 (1) 首行，再用同一方法，或在 (2) 中为每个 $k$ 选 $\delta=c'/(4k+2)$ 并取足够大的分部积分次数，得到与 $k$ 无关的正指数。

## 利用长度分离

按单位变换，证明 (1) 的点态上盖只需 $|r|=1$。此时在 $R\ge8$ 的每一测试点，取
$$
      t=R^{-1/3}e^{\delta\sqrt{\log R}},\qquad H=R^{2/3}.
$$
先令 $R$ 足够大，使 $t\le1/2$。由[低质量剪切 (3)](soft.md#大位置的半阶改进)，
$$
      |a_{r,t}(x)|\le C t^{-1} R^{-4}.
$$
在差 $a_{r,0}-a_{r,t}$ 中，第二槽是 $\nu(r)v_t$。在 $\Lambda\le H$ 上，其普通范数至多 $C\sqrt t$，第一槽 $J_\sigma[M^3 e^{-MR}]$ 的范数由 (2) 及单位 $R$ 的换元至多
$$
          C R^{-7/2} e^{-c\sqrt{\log(R/H)}} .
$$
在 $\Lambda>H$ 上，第一槽只用 $C R^{-7/2}$。第二槽因 $\nu$ 与长度对易，且 $v_t=Z-Z_t$ 在正长度成立，范数至多 $C H^{-1/2}$，用[长度尾 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验)。因此
$$
       |a_{r,0}(x)|\le C\left[
          t^{-1}R^{-4}+\sqrt t\,R^{-7/2}
               e^{-c\sqrt{\log(R/H)}}+H^{-1/2}R^{-7/2}\right].
$$
选 $\delta$ 充分小得 (1) 首行。对导数仍先固定 $t,H$，利用 (2) 的其余 $k$；[低质量剪切 (3)](soft.md#大位置的半阶改进)中固定次对数可由指数余量吸收。第二行在 $|r|R<1$ 用 $C R^{-2}$ 的小位置密度上盖，其余由第一行换元积分。

## 中心平均后的谱密度

采用[Mellin 稿](mellin.md#三种读数)的 $\alpha_X^{r,t}$，即对固定 $\sigma=\pm1$，
$$
           d\alpha_X^{r,t}
               =\tfrac12\langle(J_t+i\sigma J_w)(dM),\nu(r)Z_t\rangle .
$$
取该稿的 Gaussian 轨道平均或伸缩不变概率平均，记所得测度的密度为 $f(M)$。对 $j\ge0$，$r+t\ne0$，$0<M\le1/2$，令 $n=\log(1/M)$，则
$$
 \boxed{\quad
       |(M\partial_M)^j f(M)|
        \le C_{j,r,t}
           \begin{cases}
              M^{-5/12}e^{-c_r\sqrt n},&t=0,\\
              M^{-1/3}(1+n)^{B_j},&t\ne0 .
           \end{cases}
      \quad}                                                        \tag{3}
$$
$B_j<\infty$ 为固定幂。特别在 $t=0$ 的 $N_r$ 读数中，$M^{-1/12} f$ 在 $(0,1)$ 二次可积，且还能多乘 $e^{c_r\sqrt n/2}$。这里要去掉 Mellin 线的严格内缩，需保留复带边界处的增长次数。

### 对数变量的全纯带

令 $d\alpha$ 为平均后的测度，写
$$
         G(u)=e^{7u/2}\int M^3e^{-M e^u}\,d\alpha(M).
$$
在实轴由 (1) 和[两条剪切读数](soft.md#大位置的半阶改进)，
$$
 |G(u)|\le
        C_{r,t}\begin{cases}
             e^{-u/6-c\sqrt u},&t=0,\\
             (1+u)^2 e^{-u/2},&t\ne0
          \end{cases}\qquad (u\ge0).
$$
对 $u\le0$，用质量图得 $Ce^u$。再记
$$
       \Theta=\pi/2+\theta_*,
            \qquad \theta_*=\begin{cases}\pi/2,&t=0,\\
                                           \pi/4,&t\ne0.
                             \end{cases}
$$
有全纯带及某个固定幂 $B$，
$$
       |G(u+iv)|\le C_{r,t}(\Theta-|v|)^{-B}
                  \qquad(|v|<\Theta,\ u\in\mathbb R).              \tag{4}
$$

核对 (4)。先对单枚 $X$ 上的 Gaussian 轨道平均计算。以 $s$ 为实轨道参数，$z=u+iv$，$J_\sigma=J_t+i\sigma J_w$，则
$$
 G(z)=\frac1{2\sqrt\pi}\int e^{-s^2+s/2}\, e^{7(z+s)/2}
   \big\langle J_\sigma[M^3 e^{-M e^{\overline{z+s}}}],\
                          P\nu_X(re^{-s})Z_{te^{-s},X}\big\rangle\,ds .
$$
$P$ 为 $|j|=2$ 的投影。初始 $|\Im z|<\pi/2$。在 $|\Im(z+s)|<\pi/2$ 下带 $e^{7(z+s)/2}$ 的第一槽范数上盖为 $C(\cos(\Im(z+s)))^{-7/2}$，由剪切质量线性上盖。第二槽在 $|\Im s|<\theta_*$ 依[Mellin 稿 (5)](mellin.md#共同伸缩的复带)全纯，其上盖可取为
$$
              C_{r,t}e^{C|\Re s|}(\theta_*-|\Im s|)^{-B_0}.
$$
具体地，对 $N_q$ 取 $|q|=1$ 的单位，$P\mathscr R(q)$ 只损两次逆角距，有理波各分母均有角距乘 $1+M$ 的下盖。$\kappa Z_q$ 的参考长度上盖中把 $e^{-c\lambda}$ 换成 $e^{-\delta\lambda}$，$\delta$ 与角距可比。一次 Euler 导数只多一固定长度幂，二幂和至多损固定次 $\delta^{-1}$。对两枚非零参数，清分母后的两次单变量移线也只用真实有理波，代价至多固定次角距逆幂。双 Fourier 反演的额外因子至多 $C\delta^{-2}$，因积分核可留出 $\exp(-c\delta\max(|\xi|,|\eta|))$。除回的总动量因子因 $r+t\ne0$ 且共同伸缩的角度不超过 $\pi/4$ 而没有额外角距损失。这些估计都只在底空间使用。

令 $\Im s=-v\theta_*/\Theta$，到两条开带边界的距离各为 $\Theta-|v|$ 的固定正倍数。用复 $s$ 直线给出延拓，相邻直线在共同的 $z$ 域内由 Cauchy 给同一函数，因高斯吸收全部实方向增长。得 (4)。伸缩不变概率的情形可再对 $X$ 积分，结果在实轴等于原概率读数。

### 在半个直角处还原

对 $u\ge2$，在上下两带分别把 $G(z)$ 乘 $e^{(z-u)^2}$。实轴上界仍可取 $C(1+u)^2 e^{-a u-b\sqrt u}$，其中 $t=0$ 时 $a=1/6,b=c>0$，$t\ne0$ 时 $a=1/2,b=0$。这是用 $|u-x|^2$ 的高斯吸收平移费用。外边界选 $|\Im z|=\Theta-1/u$，由 (4) 只花 $C(1+u)^B$。取足够大 $u$，三线定理在 $u\pm i\pi/2$ 给
$$
   |G^{(j)}(u\pm i\pi/2)|
           \le C_j(1+u)^{B_j}
                  \exp\!\left[-\left(1-\frac{\pi}{2\Theta}\right)
                                       (a u+b\sqrt u)\right].
                                                                    \tag{5}
$$
导数只需在半径 $c_0/u$ 的圆上用同一估计，再用 Cauchy。$u\le-2$ 时以原实轴的 $Ce^u$ 及一固定较小外带同样可得指数衰减。也可将两端论证用于 $|\Im z|\le\pi/2$ 整段。

令 $d\gamma(y)$ 是 $M^{-1/2}d\alpha(M)$ 在 $y=\log M$ 下的推前。由测度在每个二幂质量段的 Cauchy 上盖，此测度在每个单位区间全变差一致有界。实轴上
$$
     G(u)=\int K(u+y)\,d\gamma(y),\qquad K(v)=e^{7v/2}e^{-e^v}.
$$
记 $H(u)=G(u+i\pi/2)+G(u-i\pi/2)$，Fourier 变换用 $e^{-i\xi u}$。则
$$
      \widehat{\gamma}(-\xi)
        =\frac{\widehat H(\xi)}
                   {2\cosh(\pi\xi/2)\,\Gamma(7/2-i\xi)}.           \tag{6}
$$
实轴卷积先用 Schwartz 核的温和分布公式。对 $G$ 移线可由 (5) 及其两端估计完成。相乘和相除先在紧频窗作，随后用下述上盖恢复全轴。

右边的乘子在 $|\Im\xi|\le b_0<1$ 全纯并有 $C_{b_0}(1+|\xi|)^{-3+b_0}$ 上盖，直接用 Gamma 函数的竖带估计。因此其逆 Fourier 核受 $C_{b_0}e^{-b_0|u|}$ 控制。取 $b_0=1/2$，由 (6) 可将 $\gamma(-du)$ 还原为该核与 $H$ 的卷积。$H$ 的全部导数满足 (5)，卷积保持其中的指数及固定对数幂。在 $t=0$ 时将固定幂吸收到稍小的平方根指数中。因为 $\gamma$ 的密度在 $y=-u$ 处等于 $e^{-u/2}f(e^{-u})$，即得 (3)。这里的复带只用于取到 Mellin 指数的端点，不依赖实际谱逐质量的解析性。

## 不平均切线时的质量窗

单枚切线上的 $N_r$ 仍可保留[窄质量窗 (1)](mellin.md#三种读数)的核 $K_h$。令 $n=\log(1/M)$，$h=1+\delta\sqrt n$，$\delta>0$ 充分小，则
$$
 \left|\frac1M\int K_h(\log(M/u))\,d\alpha_X^{r,0}(u)\right|
             \le C_r M^{-1/3}e^{-c_2\sqrt n}.                       \tag{7}
$$
此处只用 $G$ 的实轴上盖，故不要求轨道积分。具体沿用 $\gamma,K$ 的定义，设 $L_h(v)=e^{v/2}K_h(v)$。左侧不取绝对值、乘 $e^{-n/2}$ 后恰是 $L_h$ 与 $\gamma(-du)$ 的卷积在 $n$ 处。其 Fourier 表达为 $\widehat G(\xi)\widehat L_h(\xi)/\Gamma(7/2-i\xi)$。在 $|\Im\xi|\le1/2$，由高斯和支在 $[-2h,2h]$ 的三角密度，后一乘子的积分范数至多 $C e^{C h}$。移线给逆核上盖 $C e^{C h-|u|/2}$。与 $G$ 卷积再用 (1)，取 $\delta$ 足够小，得 (7)。这是磨光后的有号配对，未给任意单枚切线上的无窗密度。

**界限。** (1) 与 (3) 都只涉及剪切配对中的交叉项。它们没有排除 $N_r$ 本身，也没有把低质量的剪切行上盖升级到全自旋空间。
