# 固定单位平移的一项 Markov 转移概率

采用 [对数积分](entropy.md) 的候选输入。这里把 [两窗差 (3)](triple.md#无需场单位的两项判据) 中的 Jensen 缺口进一步改为等权点的一枚二阶导数。对概率窗 $f,g$ 写
$$
            P_X(f,g)=T_{f+g}(f,g)
                    =-\int_0^\infty D^2 Q_X(t(f+g))[f,g]\,dt ,      \tag{1}
$$
其中 $T$ 为 [Markov 核 (2)–(4)](kernel.md#正算子)。原格站权的同式记为 $P(\mu,\nu)$。由 $T_{f+g}(f+g,f)=T_{f+g}(f+g,g)=1$ 和半正定性，
$$
     0\le P_X(f,g)\le\tfrac12,\qquad
        2-4P_X(f,g)=T_{f+g}(f-g,f-g) .
$$
原格同样。若 $\mu,\nu$ 不交，先按 $\mu$ 选一站，沿 $(\mu+\nu)/2$ 的 Markov 核走一步，落在 $\nu$ 支撑的概率恰为 $P(\mu,\nu)$。因为 $T_{a w}=T_w/a$，转移矩阵的目标站权正好抵消这个二倍因子。此定义不使用场单位。

## 判据

固定一枚边长 $1/10$ 的开立方 $D$。在前述输入下，有
$$
 \boxed{\quad
   \text{Comparator C}\quad\Longleftrightarrow\quad
   \lim_{R\to\infty} P(\mu_R^f,\mu_R^{\tau_{e_1} f})
      \text{ 存在，对每枚光滑紧支于 } D \text{ 的概率窗 } f .
 \quad}                                                            \tag{2}
$$
其中 $\mu_R^f$ 是 [格胞权](entropy.md#原格判据)。沿给出切线 $X$ 的任一原格列，左边读数趋于 $P_X(f,\tau_{e_1}f)$。确实将原格磁荷替成 $u_R^{-1}Q(tu_R\mu_R^\cdot)$ 后 (1) 不变。有限强度的导数按局部整函数收敛传递，$[A,\infty)$ 的积分绝对值由 $D Q_X(A(f+g))[f+g]\le C_D/A$ 上盖，原格相应单位下一致。零附近的一致性同 [格上传递 (4)](entropy.md#归一化和传递)。故 C 给 (2) 右边。

假设 (2) 右边成立。与 [两窗差稿末节](triple.md#两个相同的远隔窗口) 相同，对任意概率窗 $f$，$L$ 充分大，先将其缩到 $D$ 再把格宽分母相应改成 $R/L$，并在取极限后去掉共同平移。由此得到
$$
        P_X(f,\tau_{L e_1} f)=P_Y(f,\tau_{L e_1} f)
$$
对所有方差一切线 $X,Y$ 成立。

## 远距离展开

写 $q(t)=Q_X(t f)$，$K=K_X(L e_1)$。则
$$
             \boxed{\quad
       P_X(f,\tau_{L e_1} f)
             =4K\left[\int_0^\infty q(t)q'(t)^2\,dt+o(1)\right].
             \quad}                                                \tag{3}
$$
积分严格正有限。近零用 $q(0)=0$、$q'(0)=1$。无穷远用 $q$ 有界及 $0\le q'(t)\le q(t)/t$。

为核对余项微分，置 $g=\tau_{L e_1} f$，令
$$
    R_L(a,b)= Q_X(a f+b g)-q(a)-q(b)
                           +K q(a)q(b)(q(a)+q(b)).
$$
由 [t13w 两窗三次式 (2)](../../20261211-scale-rigidity/response/cubic.md) 及同稿证明，对某 $\eta>0$
$$
          \sup_{a,b\ge0}|R_L(a,b)|\le C K L^{-\eta}.                \tag{4}
$$
这里需要强度一致性。对实非负强度，两端各除自身配分，所得指数权的绝对一阶矩均为一。上述三次式分子的一奇一偶交叉项误差上盖只用这两个绝对一阶矩，分母同样如此，参见 [多盒原格式 (2) 及其证明](../../20261211-scale-rigidity/response/addition.md)。固定盒的各磁荷也由 $L^1$ 上盖一致控制。故同一证明给 (4)。在 $a,b$ 同处固定小复圆盘时，每份绝对一阶矩有共同上盖、分母一致离零，仍有 (4)。Cauchy 估计遂给 $0\le t\le t_0$ 时 $|\partial_{ab}R_L(t,t)|\le C K L^{-\eta}$，其中 $t_0>0$ 固定。

在 $t\ge t_0$，对 $A,B\in[1/2,3/2]$ 考察 $R_L(t A,t B)$。它关于 $A,B$ 的每个固定阶实导数都有不依赖 $t,L$ 的上盖。事实上 $F(A,B)=Q_X(t A f+t B g)$ 在 $\Re A,\Re B>0$ 全纯且实部非负，由多变量 Lee–Yang、正实部磁化及 [远端传递 (3)](../../20261211-tangent-uniqueness/transport/charge.md) 得出，亦见 [t13w 正方向 (4)](../../20261211-scale-rigidity/zero/phase.md#正方向的上半平面)。在中心 $(1,1)$，$0<F(1,1)\le2q(t)\le C_f$ 用 GHS。把 $F/F(1,1)$ 以 Cayley 变换送到单位盘，用两次一元 Schwarz 或 Harnack 及 Cauchy，在固定紧盒得到各阶共同上盖。单窗项同理，$K$ 有界，故余项也满足该上盖。

取任意固定整数 $m>2$。用 $A,B$ 平面上三个方向 $(1,0),(0,1),(1,1)$ 的二阶差分逼近混合导数，各方向沿直线用 $m$ 个等距节点插值到 $m-1$ 次。对步长 $\lambda$，节点值项上盖 $C_m K L^{-\eta}\lambda^{-2}$，Taylor 余项上盖 $C_m\lambda^{m-2}$。取 $\lambda=(K L^{-\eta})^{1/m}$，得到
$$
   |\partial_{ab}R_L(t,t)|
        \le C_m t^{-2}(K L^{-\eta})^{1-2/m}
        =o(K)\,t^{-2}\qquad (t\ge t_0).                            \tag{5}
$$
最后取 $m$ 充分大，使用 [滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md) 给 $K\ge c L^{-2b_*}$，有限 $b_*<3/4$，因而只需 $\eta(1-2/m)>4b_*/m$。这些步骤没有在任意大复场中使用单盒模下盖。积分后余项为 $o(K)$。主项取 $\partial_a\partial_b$ 给 $4K q(t)q'(t)^2$，即 (3)。

## 三份导数的极化

记
$$
        C_X(f)=\int_0^\infty q_f(t)q_f'(t)^2\,dt,\qquad
                        q_f(t)=Q_X(t f).
$$
这是 $f$ 的一次齐次函数。由 (3)，用一枚固定参考窗与任意 $f$ 的比值消去二点，得 $C_Y(f)=d C_X(f)$ 对全部非负光滑紧支窗和同一常数 $d>0$ 成立。以三枚相互远移的窗作 [三窗极化 (6)](triple.md#一枚窗的立方确定全律)，得到
$$
       S_Y(f,g,k)=d S_X(f,g,k),\qquad
       S_X(f,g,k)=\int_0^\infty
                 \sum_{\rm cyc}q_f(t)q'_g(t)q'_k(t)\,dt .            \tag{6}
$$
极化中的公共系数二消去。对每个固定 $t>0$，合成窗磁荷收敛到各磁荷之和。沿强度的导数也收敛，因函数均凹且极限可微，可直接用左右割线夹逼。各合成磁荷上盖 $C\min(t,1)$，导数上盖 $C\min(1,t^{-1})$，故有支配收敛。

令 $a_f(s)=e^{-s/3}q_f(e^s)$，那么 $e^{2s/3}q_f'(e^s)=(\partial_s+1/3)a_f(s)$。两者都有两端指数衰减。在 (6) 中给 $f,g$ 分别乘 $e^u,e^v$，换 $t=e^s$，除掉 $e^{(u+v)/3}$，然后对 $u,v$ 作双 Fourier 变换。与 [不带导数的三重积 (8)](entropy.md#极化与双-fourier-变换) 相比，左右同乘
$$
 \begin{aligned}
 & (1/3+\mathrm i\xi)(1/3+\mathrm i\eta)
 +(1/3+\mathrm i\eta)(1/3-\mathrm i\xi-\mathrm i\eta)\\
 &\hspace{26mm} +(1/3-\mathrm i\xi-\mathrm i\eta)(1/3+\mathrm i\xi)
            =1/3+\xi^2+\xi\eta+\eta^2>0 .
 \end{aligned}
$$
因而仍得到该稿 (8)，其余恢复步骤不变。$Y$ 与 $d^{-1/2}X$ 同律，方差一迫使 $d=1$。这完成条件等价。原格矩阵元已有正性、归一性和 $1/2$ 的共同上盖，目前尚缺其在所有实格距上的收敛。
