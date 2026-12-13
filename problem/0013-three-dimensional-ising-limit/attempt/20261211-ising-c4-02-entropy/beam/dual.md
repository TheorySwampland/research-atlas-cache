# 迹表为零时的对偶二次矩

Lacia，ising-max-02。逐条题定实际切线。采用[应力首项 (1)](../tile/even.md)、[真实迹表 (1)](table.md)、03 [联合 Gram (1)][border]、[迹槽 (3)、(5)–(6)][scalar]、[余弦判据 (1)–(4)][neumann]（Git blob 571a590f01ae、6fe4f053ae9a、eaa203bcff92）、t16w [低端比值 (1)][ratio]和各自上游候选。这里 $H=M^2$，$Q=\Lambda^2$，$U=J_c1$，$J_c=J_t+J_\ell/2$，$c(v)=\langle\zeta,v\rangle$ 是全偶部系数，$\|L_l\zeta\|\le C\sqrt l$，$L_l=\mathbf1_{\Lambda\le l}$。

## 逐条读数

用 $p>0$ 的短记号
$$
    h_p=\frac{p^2}{M^2+p^2},\quad T_p=Z-J_t h_p,\quad
    L_p^{\rm tr}=-2Z-J_\ell h_p,\quad d_X(p)=p^2 c(QT_p)/2 .
$$
上行 $T_p,L_p^{\rm tr}$ 在正长度上读。$d_X(p)$ 等同于 t16w 的定义，因为取横反射正字符。令
$$
     F_X(t)=c(Qe^{-tH}U),\qquad t>0 .
$$
配对由余弦传播按长度带绝对求和，且有共同的 $|(t\partial_t)^jF_X(t)|\le C_j t$。对一条切线若 $G_X(p,p)=0$ 于所有 $p>0$，则
$$
 \boxed{\begin{aligned}
       c(\nu(q)L_p^{\rm tr})&=0\qquad(p>0,\ q\ne0),\\
       d_X(q)&=-1\qquad(q\ne0),\\
       c(Q J_c h_p)&=2/p^2,\qquad F_X(t)=2t .
 \end{aligned}}                                                     \tag{1}
$$
$\nu(q)=1-\mu(e^{iqx})$。这些结论不使用迹波的低质量下界。

确实，由联合 Gram 首行对角为零，整个交叉行也为零，得第一行。固定 $q$，在 03 迹槽 (5) 中送 $p\downarrow0$，用低端比值和该稿 (6) 得 $0=-2(1+d_X(q))$。另一方面在第一行除以 $q^2$ 送 $q\to0$，用 $|\nu(q)|/q^2\le Q/2$，按 $L_p^{\rm tr}$ 的正长度指数尾和 $\|L_l\zeta\|$ 求和，得 $c(Q L_p^{\rm tr})=0$。正长度上 $J_c h_p=-T_p-L_p^{\rm tr}/2$，故得第三行的预解式。

在长度单位 $\sqrt t$，$e^{-tH}U$ 的余弦时间高斯在第 $k$ 个单位段的贡献支在 $\Lambda\le(k+2)\sqrt t$，普通范数至多 $C_{\epsilon}t^{-1/4} e^{-(1/4-\epsilon)k^2}$，任意固定次对数导数同理。此处用 $\rho_c([0,L])\lesssim L$，具体界由时间光滑分片及一次分部即得。按长度上盖配 $Q\zeta$ 得 $F$ 的所述界，且允许与正参数 Laplace 变换交换。于是
$$
      \int_0^\infty e^{-p^2t} F_X(t)\,dt
                    =p^{-2} c(QJ_c h_p)=2p^{-4}.
$$
唯一性给出 (1)。事实上对于余弦原像紧支的任意偶 Schwartz 窗 $\chi$ 还有
$$
                 c(QJ_c\chi)=-\chi''(0).                           \tag{2}
$$
因为 $r\mapsto c(Q\cos(rM)U)$ 在余弦时间测试上为偶温和分布，由 $\|L_l\zeta\|$ 和余弦传播在单位片上只付多项式。它与 $r^2$ 在全部中心高斯测试上相同。对宽度取各阶导数得所有偶 Hermite 测试，奇阶由对称性。删去 $Q$ 时同法或直接由低质量定义得 $c(J_c\chi)=\chi(0)$。

## 振子两槽

定义
$$
 \begin{gathered}
     t=(4s^2)^{-1},\quad v_t=e^{-tH}U,\quad
     W_s=s^{-1/2}e^{s^2Q/2}v_t,\quad
     V_s=s^{1/2}e^{-s^2Q/2}\zeta,\quad
     \mathfrak h_s=\tfrac12(s^{-2}H+s^2 Q),\\
     A_s=\|W_s\|^2,\qquad B_s=\|V_s\|^2,\qquad
     \dot{\phantom{A}}=\partial_{\log s}.
 \end{gathered}
$$
采用[热传递 (3)](../glancing/evolution.md)的型微分及[内部质量型 (3)](../review/internal.md)，这里全偶点源的幂为 $1/2$。不用迹表为零就有
$$
 \boxed{\begin{gathered}
       A_s,B_s\asymp1,\qquad \langle V_s,W_s\rangle=1,\\
   \left.(\mathfrak h_s-\tfrac12)\right|_{(W_s,V_s)}
      =\begin{pmatrix}
          \dot A_s/2 & F_X'(t)/4-1/2\\
          F_X'(t)/4-1/2 &-\dot B_s/2
        \end{pmatrix}.
 \end{gathered}}                                                    \tag{3}
$$
矩阵按所给两向量拉回二次型，不假定正交。此处 $F_X'$ 为普通时间导数。共同实结构可取，所有项实。

确实，两槽在 $\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$。$W_s$ 的正指数费用在前面余弦时间高斯中由 $e^{(k+2)^2/8}$ 支付；在质量图上还要付一次质量及平台的导数，前者增加一次时间分部，后者只多 $C s(1+k)$ 的因子，取固定小 $\epsilon$ 即可。$V_s$ 用 03 余弦判据 (4)。两条普通上盖和配对给下盖。第一对角元由热传递 (3) 的同一型恒等式给出，这里初始数据直接对 $e^{-H/(4s^2)}U$ 微分，余弦分片允许保留正权，正规化另出 $-1/2$。第二对角元用
$\|M e^{-s^2Q/2}\zeta\|^2=s^4\|\Lambda e^{-s^2Q/2}\zeta\|^2$。

核对交叉。$H\zeta=0$ 按紧长度型测试解释，由 03 余弦判据 (3)–(4) 的证明，先用 $z_b$ 再取极限。在紧长度上按二重交换子
$[Q,[H,Q]]=8Q$ 有
$$
     e^{-aQ}H e^{aQ}=H+a[H,Q]-4a^2 Q .
$$
可对指数先乘共同长度平台，用有限型域内的微分式证明。取 $a=s^2/2$，右侧配 $\zeta,v_t$ 时，$H$ 项为零，交换子给 $-c(QHv_t)=F_X'(t)$，最后项代入 $\mathfrak h_s$ 后与势项抵消。去大端平台用上述高斯余量，$Hv_t$ 同样有该余量，$\zeta$ 的局部质量图由 03 余弦判据 (4) 控制。这给 $\mathfrak h_s(V_s,W_s)=F_X'(t)/4$，证毕。

## 取等的范围

若 $F_X(t)=2t$ 且所有 $s>0$ 都有 $W_s\in\mathbb C V_s$，则 $Z_X=0$ 于正长度。为证此式，写 $v_t=n(t)e^{-Q/(4t)}\zeta$，由 $c(v_t)=1$ 知 $n>0$。对归一式求导，用 $F_X(t)=2t$，得
$$
      n'(t)/n(t)=-F_X(t)/(4t^2)=-1/(2t).
$$
故 $n(t)=a/\sqrt{\pi t}$，$a>0$。以 $p e^{-p^2t}$ 积分得 $J_c[p/(M^2+p^2)]=a e^{-p\Lambda}\zeta$。普通范数两端可积，余弦判据 (4) 与点源配对给 $a=a_c(p)$，于是该稿 (1)–(2) 推出 $Z_X=0$。这里只将全体 $s$ 的平行用于该条切线。单独的 $F_X(t)=2t$ 尚未给出平行。

[border]: ../../20261211-ising-c4-03-even-channel/ray/border.md
[scalar]: ../../20261211-ising-c4-03-even-channel/ray/scalar.md
[neumann]: ../../20261211-ising-c4-03-even-channel/ray/neumann.md
[ratio]: ../../20261211-conformal-locality/ray/ratio.md
