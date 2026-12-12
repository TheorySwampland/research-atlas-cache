# 一枚磁波在反向零旋转下的精确增量

Lacia，ising-max-02。题定实际切线紧族，轴距一二点为一。逐条用 [全自旋首项 (1)](../glancing/uniform.md)（2442d899）、t16w [单磁支撑 (1)–(3)][scalar]、[适配轴 (3)][step]、[换元 (3) 后][scale]、[固定切线的磁长度表示][fixed]和[纯幂等号的选择][select]，后五页 Git blob 为 5064b92927dc、d0d6e9d3170c、0d6cfd524483、61be634f40e9、2774200c0ad9。保留各项候选条件。不取负转移窗，不用高阶迹极点。下述 $Q_+$ 是**物理**二次荷，$Q$ 是内部长度平方。

## 判据与速率

令 $2ab=k^2+M^2,\ H=M^2,\ Q=\Lambda^2,\ Q_+=b(-\partial_k^2+Q)$，$\Pi$ 为整个物理单磁空间的正交投影。外测度用 $db\,dk/b$，与单磁支撑稿换光向单位，磁谱 $d\rho_X(m)$ 仍满足 $K_X(r)=(2\pi/r)\int e^{-rm}d\rho_X$。保持 $a$ 的零旋转在磁空间上为
$$
   (U_v f)(a,k,m)=f(a,k+va,m),\qquad U_v=e^{ivN}.
$$
取
$$
  \xi_X=e^{-a-b}\Phi_X,\qquad \psi_X=e^{-a}\Pi Q_+\xi_X,\qquad
  g_X(r)=\sqrt{K_X(r)},\quad X_r=\sigma_{\log r}X .
$$
有一个由该条切线唯一确定的非负有界数 $D(X)$，使对每个 $v>0$，
$$
 \boxed{\begin{aligned}
    \left|\|(U_v-I)\psi_X\|-g_X(1/v)D(X_{1/v})\right|&\le C v,\\
           D(X)=0\quad &\Longleftrightarrow\quad
                    X\ \text{的磁场全律伸缩协变}.
 \end{aligned}}                                                       \tag{1}
$$
常数一致。$D$ 是下文 (2) 的无截止增量，第一行不是全角差商在单条轨道上的极限假设。由于全体实际切线 $K$ 对每个固定伸缩为双射，
$$
 \boxed{\quad
     \lim_{v\downarrow0}\ \sup_{X\in K}
        \frac{\|(U_v-I)e^{-a}\Pi Q_+\xi_X\|}{g_X(1/v)}
          = \sup_{Y\in K}D(Y).
       \quad}
$$
右侧为零等价于 Comparator C，采用[全格距与正归一化](../glancing/family.md#全格距混合矩及正归一化)及其排除慢漂移的候选前提。给一条固定切线的小增量不直接给该条切线自身固定，因为 (1) 读的是换单位以后的 $X_{1/v}$。在 $K$ 上有共同 $O(v^\alpha)$ 上盖，其中 $\alpha=1/2+\delta_-$。只须共同 $o(v^\beta)$ 上盖即可，$\beta=1/2+\delta_+<3/4$。没有从 $O(v^\alpha)$ 得到这个改进。

## 无纵向截止的波

写 $t=1/(2b)$，$f_t(m)=e^{-tm^2}$，$U(t)=J_X f_t$，$h_t=J_X^*Q U(t)$。在 $a,k,m$ 或 $b,k,m$ 两套坐标中，$da\,dk/a=db\,dk/b$ 按正测度换算。定义局部平方可积函数
$$
 \begin{aligned}
     F_X(b,k,m)
        &=e^{-a-k^2/(2b)}
               \big((1-k^2/b)f_t(m)+b h_t(m)\big),\\
     D(X)&=\|(U_1-I)F_X\|_{L^2(db\,dk\,d\rho_X/b)} .
 \end{aligned}                                                       \tag{2}
$$
$\psi_X=e^{-b}F_X$，由普通横向 Gaussian 的二阶导数和内部长度演算给出。确实 $e^{-b}$ 允许在 $Q_+$ 图内取 $\xi_X$，见下面的分带上盖，去掉 $\Pi$ 也成立。$F_X$ 自身在 $b$ 的大端未必有普通范数。记 $I_L=\{L^2\le b<4L^2\}$。有
$$
  \|\mathbf1_{I_L} F_X\|\le C g_X(1/L),\qquad
  \|\mathbf1_{I_L} N F_X\|\le C L^{-1}g_X(1/L).
                                                                    \tag{3}
$$
第二式局部按弱导数，$iN=a\partial_k+k\partial_b$ 用 $b,k$ 独立坐标读取。$a=(m^2+k^2)/(2b)$ 可能很大，故在输出一侧加了与 $N$ 强对易的 $e^{-a}$。对 $f_t$ 有 $\|(tm^2)^j f_t\|\le C_j h_X(L)$，$h_X(L)=g_X(1/L)/\sqrt L$。对 $h_t$ 和 $t\partial_t h_t$ 由单磁长度支撑的 Gaussian 分片上盖 $C L^{-2}h_X(L)$。$N$ 中 $a\partial_k$ 的 $a$ 用 $e^{-a}$ 支付，$k\partial_b$ 的 $k$ 用横 Gaussian 支付，两项均只多出 $L^{-1}$。再由 $k$ 的积分给出 $L^{1/2}$，得 (3)。第一式不需 $e^{-a}$，并可把 $h_t$ 换成 $Q U(t)$，故给出所需的原向量图。

在 $b\le 2$ 以光滑窗截取 $F_X$ 有普通范数。余部由 (3) 有 $N$ 导数的普通范数，因高端按 $L^{\beta-1}$ 可和，截断导数也满足相同上盖。在 $a,k,m$ 表示下沿 $k$ 积分弱导数，给 $D(X)\le C$。这一步对局部函数即可，或先在大端作光滑截断，截断误差的导数普通范数趋零。

同样，$(1-e^{-b})F_X$ 的 $N$ 导数有共同普通上盖，低端部分在 (3) 中多得 $L^2$，包括 $k\partial_b$ 打在因子上的项。故所有实 $v$ 有
$$
     \|(U_v-I)(1-e^{-b})F_X\|\le C |v|.
$$
对 $F_X$ 本身取 $b=v^2 B,\ k=v K,\ m=v n$，动量 $a$ 不变。$U_v$ 变成新单位的 $U_1$。磁质量的测度变成
$$
             d\rho_X(vn)=v^{-1}K_X(1/v)d\rho_{X_{1/v}}(n)
$$
即按 $m\mapsto m/v$ 推前。内部长度平方按 $v^{-2}$ 变换，恰被 $b$ 的 $v^2$ 抵消。具体用换元稿 (3) 后的内部酉，先对两端质量测试、再用 $Q$ 的图范数换元，得 $v^2 h_{1/(2v^2B),X}(vn)=h_{1/(2B),X_{1/v}}(n)$。因此
$$
       \boxed{\quad \|(U_v-I)F_X\|=g_X(1/v) D(X_{1/v}) .\quad}        \tag{4}
$$
$dk$ 额外的 $v$ 已抵消谱测度的 $v^{-1}$。这给 (1) 第一行。

## 一次位移为零迫使全线为常数

若 $D(X)=0$，则对几乎每一 $a,m>0$，$F_X$ 是 $k$ 的周期 $a$ 函数。在 $|k|$ 足够大时 $b>1$，由 (3) 在大端的可和性，沿该线的 $k$ 弱导数平方可积于尾段。周期性迫使该导数为零，故在整条线上为常数。写
$$
    F_X=e^{-2a}\left[1-2a+2d_t(m)\right],\qquad
    d_t(m)=tm^2+\frac{e^{tm^2}}{4t}h_t(m),
                  \qquad t=\frac{a}{m^2+k^2} .
$$
在 $k>0$ 上换元，$d_t(m)$ 对几乎每对 $a,m$ 在 $0<t<a/m^2$ 几乎处处恒定。取 $a$ 的无界良点列得到同一可测函数 $d(m)$。由 $t$ 在各质量紧带的二次范数连续，得到
$$
           h_t(m)=4t(d(m)-tm^2)e^{-tm^2}\qquad(t>0).               \tag{5}
$$
极小的 $t$ 足以确定此函数。对固定 $u<\infty$，$0<t<u^{-2}$，按[负转移首项 (4) 之前](head.md#证明)的单槽式，
$$
    \|\mathbf1_{m\le u}(h_t/(4t)-A_X(t))\|_2
              \le C h_X(u)(u\sqrt t)^\eta .
$$
$A_X(t)$ 有界，沿一列 $t\downarrow0$ 收敛至 $d_0$。由 (5) 在同一列上可取每个 $u$，得 $d(m)=d_0$。未假定 $\Pi$ 保持长度支撑。

$Q$ 自伴，在 $U(t)$ 与 $U(r)$ 间交换两端，用 (5) 得
$$
    (t-r)\big(d_0 n_X(t+r)+(t+r)n_X'(t+r)\big)=0,\qquad
                   n_X(z)=\int e^{-zm^2}d\rho_X .
$$
所以 $n_X(z)=C_X z^{-d_0}$，$d_0\in[\delta_-,\delta_+]$。由 Laplace 唯一性，磁谱为正常数乘 $m^{2d_0-1}dm$。再用 (5) 得 $\|\Lambda U(t)\|^2=\int |f_t'(m)|^2d\rho_X$，由选择稿第一步中 Gaussian 等号的推导，$X$ 的整场律以 $1/2+d_0$ 伸缩。反向，固定切线的磁长度表示直接给 (5)，$d(m)$ 是该常数，故 (2) 的 $F_X$ 仅依赖 $a$，即得 $D(X)=0$。

## 对数幂与实际尺度

若 $X$ 非固定，对每个 $0<v\le1$ 取 $Z=X_v$，(1) 给严格下盖
$$
       \|(U_v-I)\psi_Z\|\ge D(X)g_Z(1/v)-Cv .
$$
这里 $g_Z(1/v)\gtrsim v^\beta$，$v$ 项确为低阶。因而以 $g_Z(1/v)$ 为单位提高到任意一致的趋零因子就够，单有有界因子不够。此页给的是磁投影的增量。未把普通物理波所有高自旋部分的模连续性当作已知，亦无须把 $\Pi$ 放入 $Q_+$ 的算子域。

[scalar]: ../../20261211-conformal-locality/light/scalar.md
[step]: ../../20261211-conformal-locality/marginal/step.md
[scale]: ../../20261211-conformal-locality/disk/inverse.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
[select]: ../../20261211-conformal-locality/light/selection.md
