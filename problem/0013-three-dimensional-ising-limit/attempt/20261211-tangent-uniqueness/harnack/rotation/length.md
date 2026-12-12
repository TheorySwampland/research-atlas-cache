# 低质量和有界自旋乘积下的短真长度幂界

Lacia，t16v。候选推导。采用 07 [近单点的自旋逃逸][low]和[角频尾][angle]、06 [统一严格收缩 (3)–(5)][short]、02 [内部质量图 (1)][graph]及它们所列的逐切线前件。特别需要角平均的真实应力公式，07 的固定轴消去也须覆盖完整磁网。下文不假设一条切线有伸缩律。

令 $X$ 遍历实际切线，$M$ 是内部质量，$S$ 是静止自旋，$J=MS$，$G(g)=\mu(g)$ 是横向中心概率的乘子，$\Lambda^2=\mu(x^2)$。记
$$
   B=M\vee |J|,\qquad P_L=\mathbf1_{B\le L},\qquad
   Q_{r,d}=\mathbf1_{\{\mu([-r,r])\ge1-d\}} .
$$
$M,S$ 强对易，$B$ 无须与 $\mu$ 对易。目标是把 06 的一次严格收缩升为任意低 $B$ 输入上的幂界。只控制乘一次固定窗后的高 $B$ 尾。复合时允许跳过若干个中间尺度。

## 结论

存在 $d,\beta>0$，使每个 $r,L>0$ 都有
$$
 \boxed{\quad
      \|Q_{r,d}P_L\|+\|\mathbf1_{\Lambda\le r}P_L\|
                    \le C\min(1,(rL)^\beta).
       \quad}                                                       \tag{1}
$$
因此对 $0<s<\beta$ 有
$$
 \boxed{\qquad
          \|\Lambda^{-s}w\|\le C_s\|B^s w\|,
                      \qquad w\in\operatorname{Dom}B^s .
        \qquad}                                                     \tag{2}
$$
特别地，每个单位向量有 $\|\Lambda w\|\|B w\|\ge c$，故在 $|S|\le N$ 上有 $\|\Lambda w\|\|Mw\|\ge c/(1\vee N)$。允许任意翻号和重数。这里不控制任意高 $|S|$ 时所需的 $\|\Lambda w\|\|Mw\|$ 一致下盖。

## 固定乘子的选择

光向坐标取 $b=P\cdot n>0$、横动量 $k$、$a=(M^2+k^2)/(2b)$、$Y=i\partial_k$。整光线荷读为 $H_g=b\mu(g(Y+x))$。取外波等距嵌入
$$
       Z w=z(b,k)w,\qquad z(b,k)=\phi(b)\zeta(k)
$$
于测度 $db\,dk/b$，两因子均光滑紧支，$b$ 离零。取 $\zeta$ 实非负，在 $[-3,3]$ 为正，故横向自相关在 $[1,2]$ 为正。固定
$$
      g(x)=\int_1^2 \omega(q)\cos(qx)dq
$$
其中 $\omega$ 非负光滑、紧支于 $(1,2)$ 且非零。由横移公式，适当固定 $c_z>0$ 后
$$
 \begin{aligned}
         T&=\tfrac12 I+c_z Z^*H_g Z=G(t),\\
         t(x)&=\tfrac12+\tfrac12\int_1^2 \omega_0(q)\cos(qx)dq,
                       \qquad \int_1^2\omega_0(q)dq=1 .
 \end{aligned}                                                       \tag{3}
$$
$\omega_0$ 是原 $\omega$ 乘横向自相关再归一。于是 $0\le t\le1$，$1-t(x)\asymp \min(1,x^2)$。零点附近用 Taylor 展开，其外用 $\omega_0$ 在开段上为正及无穷远的快降。

由 [06 严格收缩][short]，存在 $d_0,\theta,\eta_0\in(0,1)$，使 $\|Q_{2\theta,d_0}P_1\|\le\eta_0$，可将该稿 (3) 的 $d_0$ 取小并把半径改为其平顶区半径来得到此式。具体取该稿参数 $\theta_*,\delta_*$，令 $2\theta=\theta_*,d_0=\delta_*/2$。在 $1-Q_{2\theta,d_0}$ 上 $T\le1-c_\theta d_0$，故
$$
                  \|TP_1\|\le\eta<1 .                               \tag{4}
$$
只须一个这样的乘子。固定离零横频使下面的角频估计无需追踪小横频的代价。

## 一次截断的角频尾

先证某个 $\alpha>0$ 下
$$
             \|(1-P_L)TP_1\|\le C L^{-\alpha}
                        \qquad(L\ge1).                              \tag{5}
$$
质量部分有 $\|MTP_1\|\le C$。事实上按[内部质量图][graph]，对 $w=P_1w$ 有
$$
  \|MTw\|^2=\Re\langle T^2w,M^2w\rangle
           +\langle w,(\mu(t'^2)-\mu(t')^2)w\rangle .
$$
以下固定 $w=P_1w$ 为单位向量，$\psi=Zw$。为控 $|J|$ 尾，把输出先限在 $M\le R$，$R\ge2$。令 $\widehat h_R(\lambda)=\chi(\lambda/(C_z R^2))$，$\chi$ 光滑紧支、在 $[-1,1]$ 恒一。取
$$
   A_R=\int h_R(u)e^{iua}H_g e^{-iua}du,\qquad
   A_R(v)=U_v A_R U_{-v},
$$
其中 $U_v$ 是实验室空间旋转。$C_z$ 固定取得充分大，使
$$
       \mathbf1_{M\le R}Z^* A_R ZP_1=
       \mathbf1_{M\le R}Z^* H_g ZP_1 .                             \tag{6}
$$
这是因为两端的 $a$ 谱之差在平台内。对共同固定的实验室能带，$A_R$ 的算子上盖一致，使用 $H_g$ 的 $b$ 上盖及 $\|h_R\|_1=O(1)$ 即可。

这里需 [07 角频尾 (1)][angle] 的一个参数版本。对包含零的固定小角段 $I$、上述固定能带输入 $\psi$，有
$$
   \left(\int_I\|(A_R(v+u)-A_R(v))\psi\|^2dv\right)^{1/2}
            \le C R^N |u|^{1/8}                                  \tag{7}
$$
于充分小的 $u$，$N$ 为固定常数。下面核对 $R$ 的多项式代价，以免只从逐窗定性结论推速率。

* 在角权恒一于略大角段的版本应用该稿证明。把 $q$ 的两号分开，$1\le |q|\le2$，$|\lambda|\le C R^2$。以角片中心 $v_0$ 的标架取未来单位时间轴
$$
    u_*=\ell n_{v_0}+\ell^{-1}\bar n_{v_0}
                     +\operatorname{sgn}(q)e_{v_0},\qquad
    \ell=C'R^2 .
$$
    用该稿的转移号，$\lambda n_{v_0}+q e_{v_0}$ 在此轴上的转移是 $\lambda/\ell-|q|$。$C'$ 足够大后，宽 $c/\ell$ 角片上的转移仍小于 $-1/2$，由 $n'_{v_0}=e_{v_0}/\sqrt2$ 及二阶余项可见。分片数、每阶固定导数和换轴能带均至多多项式增长。换元 $(v,\lambda,q)\mapsto\lambda n_v+q e_v$ 在固定符号短角片上单射，时间分量确定 $\lambda$，模长确定 $|q|$，剩余角由方向确定。Jacobian 离零。
* 记角频为 $D$。在该稿 (3) 的定位中取固定 $0<\rho<1/8$。当 $D\ge C R^{N_0}$，$N_0$ 固定取得足够大，$\lambda$ 带的增加不改变同号射线定位的固定常数。具体在 $|u'|+|y|\le2D^\rho$ 的光向坐标中，线性相位里的 $\lambda y/D$ 为 $O(R^2D^{-1+\rho})$。在 $|x|\le D^{1+\rho/4},\ |t'|\le D^{\rho/4}$ 内的 Taylor 余项至多 $C R^2 D^{-1+3\rho/4}$，这里 $t'$ 是角卷积的放大变量。其余的分部积分只用固定阶导数。故每个所需的 $O(D^{-m})$ 误差至多多付 $C_m R^{N_m}$，保留的支撑仍为 $cD\le\pm v'\le CD$。用 [08 应力图 (1)][stress] 控制删除误差时也是固定阶多项式。$D<C R^{N_0}$ 直接用算子上盖，允许增加 $R$ 的次数。
* 以间距 $D^{-1/2+1/8}$ 作类空分隔，得到该稿 (4) 积分后的 $C R^N D^{-3/8}$。降能归纳中，若 $Z$ 是角积分的平方算子，$x=\langle\xi,Z\xi\rangle$，上一级满足 $x^2\le (C R^N D^{-3/8}+\|Z\|_{\rm prev})x$，其中后一项读作前级能带的压缩范数。故费用逐级相加。级数至多 $O(R^2)$，因为初始能带换轴后为 $O(R^2)$，每次至少下降 $1/2$。按片相加仍是多项式。各二幂角频的平方上盖乘 $D^{1/4}$ 后可和，给出 $1/8$ 阶角 Sobolev 界及 (7)。

从 (7) 回到单个角，需使用输入的旋转模。由 [07 标架][frame]及[小角平均 (5)][low]，$\|(U_s-1)\psi\|\le C|s|$，因为 $M,|J|\le1$ 且 $z$ 固定光滑。将 $A_R(v+u)\psi-A_R(v)\psi$ 乘 $U_{-v}$，对两项分别把输入端的 $U_{-v-u}\psi,U_{-v}\psi$ 换回 $\psi$，代价至多 $C(|v|+|u|)$。这里所有输入在同一实验室能带。故在 $|v|\le |u|^{1/12}$ 上取二次平均得
$$
            \|(U_u-1) A_R\psi\|\le C R^N |u|^{1/12}.               \tag{8}
$$
此步没有对随角变动的向量使用 (7)。

对 $E=\mathbf1_{\{M\le R,\ |J|>L\}}$，用一枚光滑概率窗 $\omega_\delta(u)=\delta^{-1}\omega_*(u/\delta)$，$\omega_*$ 支在 $(-1,1)$。当 $0<\delta\le c_z'R^{-2}$ 时
$$
           \left\|\int\omega_\delta(u)U_{-u} Z E\,du\right\|
                 \le \frac{C R^N}{L\delta}.                         \tag{9}
$$
事实上旋转后外变量均在固定的 $b>0,k$ 紧块。$k$ 改变 $O(R^2\delta)$，$b$ 改变 $O(\delta+R^2\delta^2)$。固定输出外变量和内部质量 $m$、自旋 $j$ 后，积分的振幅是反向读 $z$，相位为 $j\gamma(u)$。在略加宽紧块内，由 [07 标架][frame]，
$$
       2(1-\cos\gamma(u))
           =m^2(1-\cos u)/(bb'(u)),
$$
其中 $b'$ 是逆换元处的值。取连续带符号的反正弦得 $|\gamma'|\ge c m,\ |\gamma''|\le C R^N m$。这里 $\delta\sup|\partial_u b'|$ 可取得一致小，振幅的一阶导数至多多项式。故按 $u$ 一次分部即给 (9)，在固定紧块对外变量积分后再对内部谱积分。没有支付最低正质量的倒数。

由 (8) 先将 $A_R\psi$ 换成旋转平均，再按 (9) 把平均挪到测试侧。结合 (6) 得
$$
              \|E Z^*H_g ZP_1\|
                   \le C R^N(\delta^{1/12}+(L\delta)^{-1}).
$$
取 $\delta=L^{-1/2}$、$R=L^\sigma$，其中 $\sigma>0$ 充分小，令 $N\sigma<1/48$ 且 $\sigma<1/4$。$M>R$ 的部分有 $C/R$ 上盖。由 (3) 得 (5)，有界 $L$ 调整常数即可。

## 跳过中间尺度

记 $F(r)=\sup_X\|Q_{r,d}P_1\|$。由[单位变换][unit]，$\|Q_{r,d}P_L\|\le F(rL)$，只改变切线。共同乘法谱上有
$$
              Q_{r,d}T\ge(1-d-Cr^2)Q_{r,d}.
$$
取 $K>1$。将 $TP_1$ 分成 $P_K TP_1$ 及
$(P_{K^\ell}-P_{K^{\ell-1}})TP_1$，$\ell\ge2$。由 (4)、(5)，
$$
        (1-d-Cr^2)F(r)\le
              \eta F(Kr)+C\sum_{\ell\ge2}
                       K^{-\alpha(\ell-1)}F(K^\ell r).              \tag{10}
$$
求和项对每一块只用普通范数。高 $B$ 余量从它所在的尺度重新起算，不需再证明高 $B$ 上的乘子角图界。

先固定 $K$ 充分大，再取 $0<\beta<\alpha$ 足够小，最后取 $d,r_0>0$ 足够小，使
$$
     \eta K^\beta+
       C\sum_{\ell\ge2}K^{-\alpha(\ell-1)}K^{\ell\beta}
                   <1-d-Cr_0^2 .
$$
从 $r\ge r_0$ 向下逐个 $K$ 倍区间归纳，由 (10) 得 $F(r)\le (r/r_0)^\beta$。在 $\Lambda\le\sqrt d\, r$ 上有 $\mu(\mathbb R\setminus[-r,r])\le d$，故得 (1)。

最后按 $2^{j-1}< B\le2^j$ 和 $2^{-k-1}<\Lambda\le2^{-k}$ 分块。零质量已由 [07 零壳排除][energy] 去掉，$\ker\Lambda=0$ 亦由 (1) 和 $P_L\uparrow I$ 得到。$\Lambda^{-s}B^{-s}$ 的各块范数至多
$$
          C_s 2^{s(k-j)}\min(1,2^{\beta(j-k)}) .
$$
按 $k-j$ 可和。先对有限个输入块取平方和，再以闭性得到 (2)。对单位向量用 Jensen 和 $\|B^sw\|\le\|Bw\|^s$ 即得所述乘积界。此处可先缩小 $\beta$ 到小于一。

**边界。** (1) 中的正指数依赖一次收缩与角频上盖，未与磁指数比较。不能在高 $|J|$ 逃逸时直接去掉 $P_L$ 中的 $|J|$ 条件。此稿已核对角窗的参数依赖、固定输入换角、不同尺度投影和累积尾，未独立复证上述实际切线前件。

[angle]: ../../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[low]: ../../../20261211-ising-c4-07-radial-comparison/commutator/low.md
[short]: ../../../20261211-c4-06-exterior-response/packetcheck/short.md#一个统一的严格收缩
[graph]: ../../../20261211-ising-c4-02-entropy/review/internal.md
[unit]: ../../../20261211-c4-06-exterior-response/limit/fiber.md#变更单位
[stress]: ../../../20261211-ising-c4-08-even-spectrum/operator.md
[frame]: ../../../20261211-ising-c4-07-radial-comparison/commutator/frame.md#单腿换轴
[energy]: ../../../20261211-ising-c4-07-radial-comparison/massless/energy.md
