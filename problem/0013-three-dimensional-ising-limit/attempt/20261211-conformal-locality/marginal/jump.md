# 两径向变量例的剪切测度

使用[抽象例 (1)–(5)](spectator.md)。本页只检查[剪切测度 (1)–(2)](../midpoint/stieltjes.md)、[零转移 (1)–(2)](../midpoint/endpoint.md)和[对称核 (1)–(4)](../midpoint/symmetric.md)的代数、支撑及上盖。不存在预设的局域磁点或物理应力。所有 $M$ 积分都用显式有号密度，剪切参考测度可取 $dM$。这里的 $M$ 不同于前页的内部质量 $\mathcal M$。

## 先去掉第二份质量

取 $0<a<1/4$，先用一份长度 $r$，质量 $n$，记
$$
 \begin{gathered}
   A^{(a)}_{\sqrt S}
       =\mathcal U_a^*[(1+\sqrt S r)e^{-\sqrt S r}]\mathcal U_a,
      \qquad f_\lambda(n)=(\lambda+n^2)^{-1},\\
   T=n^2,\qquad
   F(S,\lambda,T)=(A^{(a)}_{\sqrt S} f_\lambda)(n).
 \end{gathered}
$$
对 $S,\lambda>0$，
$$
 \boxed{\quad
       F(S,\lambda,T)=\frac32 S^{3/2}
        \int_0^1
        \frac{x^{a+1/2}\,dx}
             {[(1-x)(\lambda+xT)+S x]^{5/2}} .
 \quad}                                                             \tag{1}
$$
由 Gaussian 积分
$$
     (1+\sqrt S r)e^{-\sqrt S r}
          =\frac2{\sqrt\pi}\int_0^\infty t^{1/2}e^{-t-Sr^2/(4t)}dt .
$$
例如由 $\int_0^\infty t^{-1/2}e^{-ht-z^2/(4t)}dt=\sqrt{\pi/h}\,e^{-\sqrt h z}$ 对 $h$ 求导，令 $h=1$。对 $f_\lambda$ 用热时 $u$，两次 $\mathcal U_a$ 的 Gaussian 公式给
$$
      F=\frac2{\sqrt\pi}\int_0^\infty\!\!\int_0^\infty
           e^{-u\lambda-t}t^{1/2}
           \left(\frac{t}{t+Su}\right)^a
              e^{-uT t/(t+Su)}\,dt\,du .
$$
可先在二次空间积分，变换前的范数由 $C u^{-a/2} e^{-u\lambda-t}t^{1/2}$ 上盖。令 $t=Su x/(1-x)$ 再积 $u$ 即 (1)。

对 $\xi>-(M-n)^2$ 及 $\xi\ne0$，置
$$
 \boxed{\quad
       h_a(M,T,\xi)=\frac{3M^2}{\pi}
          \int_0^1 x^{a+1/2}
                 [(1-x)(\xi+xT)-M^2 x]_+^{-5/2}\,dx .
 \quad}                                                             \tag{2}
$$
这里 $v_+^{-5/2}=\tfrac43\partial_v^2 v_+^{-1/2}$，内根处取分布值，绝不把它作为普通非负函数积分。若两根都不在 $(0,1)$ 且括号为负则为零。所用开域内内部根均简单，$\xi=0$ 处的可积取值以下按左右极限的密度理解。

取 $0\le v<1,\ L>vT/(1-v)$。则有
$$
 \boxed{\begin{aligned}
   \int_0^\infty h_a(M,T,L-vM^2)\,dM &= f_L(n),\\
   \int_0^\infty\frac{M^2}{M^2+S}\,h_a(M,T,L-vM^2)\,dM
                            &=F(S,L+vS,T).
 \end{aligned}}                                                     \tag{3}
$$

## Stieltjes 反演的端点

为证 (3)，在 (1) 取 $\lambda=L+vS$，换
$$
          u=\frac{(1-x)(L+xT)}{v+(1-v)x},\qquad
          \omega(u)=\frac{x^{a+1/2}}{(v+(1-v)x)^{5/2}}
                                         \left|\frac{dx}{du}\right| .
$$
导数的分子为 $-L+vT-2vTx-(1-v)Tx^2<0$。区间由 $x=1$ 到 $x=0$ 对应 $0<u<U=L/v$，$v=0$ 时 $U=\infty$。有 $\omega(0)=(L+T)^{-1}$。若 $U<\infty$，在上端为 $(U-u)^{a+1/2}$ 乘光滑函数；若 $U=\infty$，各 $j\ge0$ 有 $\omega^{(j)}(u)=O_j(u^{-a-j})$ 于大端。以上分别对固定 $v$ 及其余参数的允许紧片一致，$T$ 可含零。

取负实轴为割线，主支。分部得到
$$
 \begin{aligned}
  F(S,L+vS,T)&=\frac32 S^{3/2}\int_0^U
                                    \omega(u)(S+u)^{-5/2}du,\\
  G(S)&=\frac{f_L(n)-F(S,L+vS,T)}{S}
         =-S^{1/2}\int_0^U\omega'(u)(S+u)^{-3/2}du .
 \end{aligned}                                                       \tag{4}
$$
$G$ 在零处有界，在无穷处为 $O(1/|S|)$，在有限上端 $-U$ 附近为 $O(|S+U|^{a-1})$。这些界可取到割线两岸。说明估计细节如下。

* 近零在第二式对 $\omega'$ 加近零截断，分部一次。边项为 $O(|S|^{-1/2})$，剩下积分只含可积的 $|S+u|^{-1/2}$，再乘 $|S|^{1/2}$。
* $U=\infty$ 且 $|S|=B\gg1$ 时，用首式。在 $u<B/2$、$u>2B$ 直接估计，在中段加光滑窗并分部两次，得到 $O(B^{-a})$ 的 $F$。具体窗函数与 $\omega$ 的乘积二阶导至多 $C B^{-a-2}$，而 $\int_{B/3}^{3B}|S+u|^{-1/2}du\le C B^{1/2}$。有限 $U$ 时大端直接有 $F=O(|S|^{-1})$。
* $U<\infty$ 且 $|S+U|=B\ll1$ 时，在 $U-u<B/2$ 和 $U-u>2B$ 用首式直接得 $O(B^{a-1})$；在中段分部两次，二阶导上盖改为 $C B^{a-3/2}$，所得同阶。内紧片远离端点的两岸光滑性同样由局部分部给出。

因此绕割线用 Cauchy 公式，各端小圆和无穷处大圆均无贡献。对 $S=-M^2+i0$，$S^{3/2}=-i M^3$，而 $(u-M^2+i0)^{-5/2}$ 的实部是 $(u-M^2)_+^{-5/2}$。所以
$$
        -\frac{2M}{\pi}\Im G(-M^2+i0)
                   =h_a(M,T,L-vM^2).
$$
在 $v>0$ 时这份密度支在 $M^2\le L/v$，上端奇性可积。在 $v=0$ 时大端为 $O(M^{-1-2a})$，由上面对 $F$ 的上盖得到。小端为 $O(M^2)$，由 (2) 对根附近作光滑坐标替换得到，根在 $x=1$ 邻域，正区域在根左边，可把权延至 $x>1$ 而不增加正部。故 $G$ 恰是该密度对 $1/(S+M^2)$ 的积分。乘 $S$ 后送到正无穷，得到密度总积分为 $f_L(n)$，再用 (4) 得 (3)。

## 两份质量和角轨道

恢复 $b=\delta-a>0$，置 $N=\sqrt{n^2+p^2}$。定义
$$
  \boxed{\quad
    \frac{\mathscr H(M,N,\xi)}{2\pi}
        =\frac{dM}{C}\int_{n,p\mapsto N}
              h_a(M,n^2,\xi+p^2)\,d\rho_a(n)\,d\rho_b(p).
  \quad}                                                            \tag{5}
$$
右边为按 $N$ 的推前，$C$ 同[抽象例](spectator.md)。注意
$$
         (M-n)^2+p^2\ \ge\ (M-N)^2 ,
$$
故原开域 $\xi>-(M-N)^2$ 足够。在 $\xi>0$ 不需处理零端奇性。若 $\xi$ 变号，恰按各份积分上的可积密度理解，另一侧见[两个零矩](zero.md)。

取 $w=1-v,\ k\ne0,\ L=(k^2+v N^2)/w$，则 $L+p^2=(k^2+p^2+v n^2)/w$。在 (3) 逐 $p$ 取该值，得到
$$
   \frac1{2\pi}\int_M\frac{M^2}{M^2+S}
              \mathscr H(M,N,L-vM^2)
         =(A_{\sqrt S} f_{L+vS})(N)\,d\rho_\delta(N).
                                                                    \tag{6}
$$
理由是 $A_{\sqrt S}$ 在联合质量空间上正是 $A^{(a)}_{\sqrt S}$ 作用在第一份质量后压回径向部分，见[抽象例 (5)](spectator.md)。式中 $L$ 在得到的函数内最后取值。$S=0$ 时也成立，不含任何 $M$ 上的权。这就是[负转移 Stieltjes (1)–(2)](../midpoint/stieltjes.md)。在 $v=0$ 再用 (4)，即得该模型的[零转移公式 (1)–(2)](../midpoint/endpoint.md)。此处只是沿角轨道参数构造了 $\mathscr H$，未补出真实的物理矩阵元。

## 对称读数和整轴上盖

设 $f_\lambda(N)=(N^2+\lambda)^{-1}$、
$$
 \Phi_{\nu}(r)=(\mathcal U_a f_\nu)(r)
        =\int_0^\infty (2u)^{-a}e^{-\nu u-r^2/(4u)}\,du ,
$$
在 $\Phi$ 中 $f_\nu$ 的变量为 $n$。定义
$$
 \begin{aligned}
       g_{\lambda,\tau}(r)
         &= C^{-1}r^{2a-1}
             \int_0^\infty \Phi_{\lambda+p^2}(r)
                             \Phi_{\tau+p^2}(r)\,d\rho_b(p),\\
       d\Gamma_{\lambda,\tau}(M)
         &= \frac{2\,dM}{\pi M}\int_0^\infty
               (\sin(Mr)-Mr\cos(Mr))g_{\lambda,\tau}(r)\,dr .
 \end{aligned}                                                       \tag{7}
$$
则 $\Gamma_{\lambda,\tau}$ 满足[对称核 (1)–(4)](../midpoint/symmetric.md)的表示，且在 $D>0,\ R\ge2$、$\lambda$ 正紧段有
$$
 \boxed{\quad
    R^4\|\Gamma_{\lambda,R^2}\|_{\mathrm{TV}([D,2D])}
                    \le C_\lambda\min(D^3/R, R^2).
 \quad}                                                             \tag{8}
$$
特别比[零矩分带 (1)](strip.md)所需更小。

具体地，先在 (4) 的 $v=0$ 取 $S=-M^2+i0$，按 $T=n^2$ 积入 $f_\tau(N)$。这一取序也可先用 $N$ 截断。为去掉截断，在正紧 $M$ 带用[零矩稿的高端绝对估计](zero.md#恢复第二个径向变量)，在核旁乘 $f_\tau$ 更有余量。为辨认 (7) 不必将边值直接送入无限质量段。先把 $f_\tau$ 乘 $N$ 的光滑截断 $\chi(N/L)$，$\chi$ 支有界且近零为一。按 (3)–(4) 取边界值时，由 $N$ 的有界性和 $\lambda>0$ 可在局部 $M$ 带积分前后交换。另一面，(4) 中 $F$ 的物理长度表示为
$$
   \mathcal U_a^*[(1+\sqrt S r)e^{-\sqrt S r}\Phi_{\lambda+p^2}(r)] .
$$
它在 $S$ 趋负轴的固定紧片时于两份质量联合二次空间强收敛，因 $1+r$ 权可积于该向量的图范数，见下段。它与 (1) 在割面内一致，由正轴恒等式及局部质量测试后的全纯唯一性。故先送 $S$ 到上岸，再撤 $N$ 截断，得到的虚部就是 (7)，特别
$$
        d\Gamma_{\lambda,\tau}(M)=
                   \frac1{2\pi}\int_N f_\tau(N)\mathscr H(M,N,\lambda).
$$

确实 $\Phi_\nu(r)=\nu^{a-1}\Phi_1(\sqrt\nu r)$，$\Phi_1$ 在零处有界且大端为指数快降。$1+r$ 权的所需二次可积性直接由此及 $\delta<1$ 得到。并有
$$
 \begin{aligned}
    \int g_{\lambda,\tau}\,dr&=\langle f_\lambda,f_\tau\rangle,
        &\int g_{\lambda,R^2}\,dr&\le C_\lambda R^{-2},\\
    \int r^3g_{\lambda,R^2}\,dr
        &\le C\int(\lambda+p^2)^{a-1}(R^2+p^2)^{-5/2}d\rho_b(p)
                  \le C_\lambda R^{-5}.
 \end{aligned}
$$
第二行先把第一份 $\Phi$ 取在零点，再按第二份缩放 $r$。由 $|\sin v-v\cos v|\le C v^3$ 得 (8) 第一界。$g=g_{\lambda,\tau}$ 递减，且 $\int r|g'|dr=\int g\,dr$。故在 $Mr\cos(Mr)$ 的一项分部，按 $(2g+rg')\sin(Mr)$ 估计得第二界。相同计算对 $\tau$ 的固定正紧片给 $C\min(D^3,1)$ 变差上盖，$\lambda,\tau$ 的小复邻域由取实部的正参数支配，同样成立。因而带测度值实解析。用 (6) 在 $v=0$ 读到的对称公式也可由 (7) 直接验证。对 $y>0$，
$$
      \int e^{-yM}\,d\Gamma_{\lambda,\tau}(M)
           =\int_0^\infty \frac2\pi
             \left(\arctan(r/y)-\frac{ry}{r^2+y^2}\right)
                                   g_{\lambda,\tau}(r)\,dr .
$$
括号乘 $2/\pi$ 正是[位置密度 (5)](spectator.md)在 $|x|>y$ 的概率。对上述尾量按 $y$ 求负导数，再作余弦变换即给[对称读数 (3)](../midpoint/symmetric.md)，小频率二阶系数由 $\int M^{-2}|d\Gamma|<\infty$ 取得。若在余弦变换前需换序，可先对 $y\ne0$ 作测试，再用 $1-\cos(Ky)$ 的二次零点支配。
