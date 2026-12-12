# 两个预解比的实剪切正混合

Lacia，ising-c2-08。采用[有界正长度窗 (1)](ratio.md)和[磁压缩 (1)–(7)](compress.md)的实际切线与候选前提。先给一条特殊函数恒等式，独立于实际模型。它把所需的径向读数变成横频离零的正概率平均。这里正的是**混合权**，没有声称真实剪切有号测度非负。只有从径向读数换到实剪切时才用磁压缩 (1) 的附加前提。

## 正混合

令
$$
      0<\delta<1/4,\qquad h=1/2-\delta,\qquad \nu=1-\delta ,
      \qquad P_q(r)=(1+qr)e^{-qr} .
$$
用有界窗稿的 $u_z$，特别 $u_0=1$。任取一对或两对 $0\le\alpha_i<\beta_i$，令
$$
           A(r)=\prod_i \frac{u_{\beta_i^2}(r)}{u_{\alpha_i^2}(r)},
           \qquad c=\sum_i(\beta_i-\alpha_i)>0 .
$$
允许两对完全相同。存在显式正概率测度 $\pi$ 使
$$
           \boxed{\qquad
                A(r)=\int_c^\infty P_q(r)d\pi(q),
                   \qquad r\ge0 .
                \qquad}                                             \tag{1}
$$
其密度在 $(c,\infty)$ 严格正，$q\to\infty$ 时为 $O(q^{-1-2\nu})$。只需取 $0<h<1/2$。特别可将任意一对的预解比及其平方分别作此混合，平方的横频下端增为两倍。

## 负实轴上的幅角

置
$$
       L(x)=\frac{\int_0^\infty e^{-v}v^h(x+v/2)^h\,dv}
                         {\int_0^\infty e^{-v}v^h(v/2)^h\,dv} ,
       \qquad
       B(r)=\prod_i L(\beta_i r)/L(\alpha_i r).
$$
实正轴上 $L(x)=e^x u_1(x)$。确实 $x>0$ 时将积分中的
$e^{-v}v^{h+1}(x+v/2)^{h-1}$ 求导分部，得
$x L''-(2x+2h)L'+2h L=0$。于是 $e^{-x}L(x)$ 满足有界窗稿的方程，零端值一，无穷端指数衰减。与 $u_1$ 作加权 Wronskian，在无穷端为零即得相同。也可在 $K_\nu$ 的半轴积分中换元。因而 $B=e^{cr}A$，$B(0)=1,\ B'(0)=c$。

各次幂取割去负实轴的主支。上半平面中 $L$ 的被积项位于辐角 $[0,\pi h]$ 的扇形，故无零点，且连同负实上岸有 $|L(x)|\asymp(1+|x|)^h$。具体对扇形中线作实投影后，大 $|x|$ 保留 $v$ 在单位正段，小 $|x|$ 保留足够大的固定 $v$ 段即可。下半平面用共轭。更关键的是 $L(-y+i0)$ 的辐角随 $y>0$ 严格递增。它等于正数 $a(y)$ 加 $e^{i\pi h} b(y)$，$a(y)$ 取积分的 $v>2y$ 部分，$b(y)$ 取其余部分的绝对值积分。前者严格递减，后者严格递增。于是
$$
        0<\arg B(-y+i0)\le2\pi h<\pi,\qquad
            \Im B(-y+i0)=O(y^{1+2h})\quad(y\downarrow0).
$$
后式因每个 $b(y)=O(y^{1+2h})$。一对或两对的限制在这里用到。

在割平面对 $(B(r)-1)/r$ 作 Cauchy 公式。大圆因 $|B(r)|\lesssim(1+|r|)^{2h}$ 消失，小圆用 $B(r)-1=O(|r|)$。为核对后者，$L$ 的积分在 $v\le4|r|$ 上用 $O(|r|^{1+2h})$，其余用幂函数一阶估计和 $v^{2h-1}$ 在零端可积。故
$$
 \begin{aligned}
   B(r)&=1+\frac1\pi\int_0^\infty
                        \frac{r\,\Im B(-y+i0)}{y(y+r)}dy
         =1+\int_0^\infty(1-e^{-s r})\,d\eta(s),\\
   d\eta(s)&=\frac{ds}{\pi}\int_0^\infty
                                      e^{-ys}\Im B(-y+i0)dy .
 \end{aligned}                                                      \tag{2}
$$
$\eta$ 非负，按单调收敛 $\int s\,d\eta(s)=c$。它在无穷端的密度为 $O(s^{-1-2\nu})$，用 $1+2h=2\nu$。若有 $\alpha_i=0$，不要求 $\eta$ 在零端总量有限。

## 从 Bernstein 表示到横频

由 $B'(0)=c$，
$$
   -e^{cr} A'(r)=c B(r)-B'(r)
                      =\int_0^\infty (c+s)(1-e^{-sr})d\eta(s).
$$
除以 $r$ 后按正核换序，再利用 $-P_q'(r)=q^2 r e^{-qr}$。显式答案是
$$
          \boxed{\quad d\pi(q)
                  =\frac{\mathbf1_{q>c}}{q^2}
                       \int_{q-c}^\infty(c+s)d\eta(s)\,dq .\quad}   \tag{3}
$$
确实 $\int_c^{c+s} q^{-2}dq=s/[c(c+s)]$，故总量一。右侧的尾界由 (2) 得出。此证明不需要在 $q=c$ 增加原子。

## 普通范数的两份正平均

取 $0<z<t$，固定 $\delta$。令 $\pi_1,\pi_2$ 为 $(\alpha,\beta)=(\sqrt z,\sqrt t)$ 取一对和取两对的 (3)，记
$$
      C_q(s,z)=\langle U_s,\mu(\cos(qx))U_z\rangle,\qquad
             P_t=\|U_t\|^2 .
$$
注意 $P_t$ 带参数但无长度自变量时表示磁范数。$C_q$ 用 t16w [真实剪切 (3)](../../20261211-conformal-locality/midpoint/symmetric.md)读取。若[磁压缩 (1)](compress.md#只以剪切和二点测试)成立，则
$$
    \boxed{\qquad
        \left|\int C_q(t,z)d\pi_1(q)\right|^2
                        \le P_t\int C_q(z,z)d\pi_2(q).
     \qquad}                                                        \tag{4}
$$
**单组** $z,t,\delta$ 取等当且仅当这条切线的整场伸缩固定，磁维数为 $1/2+\delta$。这比直接从 (3) 恢复长度密度再取有界窗少一次反演。允许只在横频 $q\ge\sqrt t-\sqrt z$ 上作两份平均。

事实上令 $a=u_t/u_z$，由磁压缩 (2)，左侧为 $|\langle U_t,a(\Lambda)U_z\rangle|^2$，右侧为 $P_t\|a(\Lambda)U_z\|^2$。等号迫使 $a(\Lambda)U_z$ 是 $U_t$ 的倍数。两者均在质量图，由零端配对和 $a(0)=1$，系数为 $S_z/S_t$。于是直接用[有界窗 (1)](ratio.md#检验)及反向。既无须对剪切二阶矩求导，也没有先把 $a(\Lambda)U_z$ 投回单磁空间。

同样固定 $t$，对 $0<s<t$ 记 $Z_s=(u_t/u_s)(\Lambda)U_s/S_s$，$Z_t=U_t/S_t$。任意两枚 $Z_s,Z_{s'}$ 的内积都是
$$
       (S_s S_{s'})^{-1}
             \int C_q(s,s')\,d\pi_{s,s'}(q)
$$
形式的正混合，取两对 $(\sqrt s,\sqrt t)$ 和 $(\sqrt{s'},\sqrt t)$，有一对相等即省去它。故这给出整族正定核。在任意两枚不同参数上取到 Cauchy 等号，就可在共同谱上消去处处正的 $u_t$ 并改用两者中较大的参数为目标，仍得整场固定。

## 软行只用低侧虚度

取 $t>0$，以 $\pi_0,\pi_{00}$ 表 $(0,\sqrt t)$ 的单对与双对概率。保留磁压缩 (1)。此段另用 07 [正虚度比 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/sector.md)的候选输入。定义
$$
       N=\liminf_{\lambda\downarrow0}
             \frac{\int C_q(\lambda,\lambda)d\pi_{00}(q)}{S_\lambda^2}.
$$
若 $N<\infty$，则下式积分绝对收敛，并有
$$
   \boxed{\qquad
       \left|\int_{\sqrt t}^\infty
                 q^{-2}a_{X^{[q]}}(t/q^2)d\pi_0(q)\right|^2
                                  \le P_t N .
        \qquad}                                                     \tag{5}
$$
单组 $t,\delta$ 取等仍当且仅当 $X$ 的整场按 $1/2+\delta$ 伸缩。这里 $a_X(d)$ 取 07 的未乘 $d$ 规范。只使用 $0<d\le1$ 的极点，允许 $N$ 只在一列有限。这个说法没有预设全重数的无穷远磁初值。

取实现下极限的 $\lambda_n\downarrow0$，$v_n=U_{\lambda_n}/S_{\lambda_n}$。由 (1)，$\|u_t(\Lambda)v_n\|^2\to N$。对固定 $q>0$，
$$
           \langle v_n,\mu(\cos(qx))U_t\rangle
                        \longrightarrow q^{-2}a_{X^{[q]}}(t/q^2).
$$
这是[一阶反演稿的软腿求和](line.md#和实极点对接)，只用 07 及磁二点，不用该稿的额外径向等号。紧横频段上的常数一致。对 $q\ge2\sqrt t$ 用 $0<P_q(r)\le P_{2\sqrt t}(r)\le C_t u_t(r)$，按磁压缩 (2) 上盖左边为 $C_t\|u_t(\Lambda)v_n\|\|U_t\|$。于是可以直接对 $\pi_0$ 极限，得到左侧平方中的数是 $\lim\langle u_t(\Lambda)v_n,U_t\rangle$。这就给 (5)，无需把趋零虚度的余项对无穷频带直接积分。

若 (5) 取等，则 $u_t(\Lambda)v_n\to C U_t$ 于普通范数，对某个常数 $C$。为核对常数及质量型，取任意实有界光滑径向窗 $\chi$，常值于零附近且紧支。$\chi v_n\to C (\chi/u_t)U_t$ 于普通范数。由[有界窗稿 (4)](ratio.md#平方恒等式)，
$$
       \|M\chi v_n\|^2\le |\chi(0)|^2/S_{\lambda_n}
                                         +\|\chi' v_n\|^2 .
$$
右侧有界，故有弱质量图收敛。取 $\chi(0)=1$，用源配对 $\langle\Phi,v_n\rangle=1$，得到 $C=1/S_t$，特别 $N>0$。对普通图的紧长度测试 $\psi$，用在其支撑稍大段等于一的 $\chi$。按质量型局部性，
$$
        \langle M\psi,M(C\chi/u_t)U_t\rangle
          =\lim_n\langle M\psi,Mv_n\rangle=0
$$
因为 $\|Mv_n\|^2\le1/S_{\lambda_n}\to0$。若 $\psi$ 仅在质量型域，上式同样成立，分离支撑可由 $\cos(sM)$ 有限传播在 $s=0$ 取二次型差。

故 $(1/u_t)U_t$ 局部调和。为接回[有界窗 (2)](ratio.md#平方恒等式)，在质量型中取 $\chi_R^2(1/u_t)U_t$ 作紧支测试，$\chi_R$ 在 $[0,R]$ 为一、在 $[2R,\infty)$ 为零且 $|\chi_R'|\le C/R$。局部调和及径向双重对易子给
$$
     \|M(\chi_R/u_t)U_t\|^2=\|(\chi_R'/u_t)U_t\|^2 .
$$
也可直接用有界窗稿 (4) 的极化，同时把另一槽的 $1/u_t$ 平滑截断在较大的长度段外。消去右端后得
$$
       S_t=\int\big(\chi_R^2 W_0-2\chi_R\chi_R'a a'\big)
                    \,d\|\mathbf1_{\Lambda\in dr}U_t\|^2 ,
               \qquad a=1/u_t .
$$
$W_0$ 用有界窗稿 (2) 中 $z=t$ 的定义。该稿 (5) 后的指数尾和 $a(r)^2\lesssim e^{2\sqrt t r}r^{2\delta-1}$ 给交叉项 $O(R^{2\delta-1})$，于是 (2) 取等，得结论。反向在固定点直接用参考长度，$u_t v_n\to U_t/S_t$ 于普通范数，由 $0<u_{\lambda_n}\le1$ 即可。

(5) 尚未一般取等。若另已知有限长度强初值与加指数尾后的极限，只须据此代入 $N$，不必再取下极限。
