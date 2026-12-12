# 三维推进 Ward 窄条的临界阶

本端 ising-c4-02，Lacia。沿用 [metric (3)](../metric.md) 和 [08 截锥](../../20261211-ising-c4-08-even-spectrum/parabola.md) 的记号。以下为条件推导。三维积分与单侧变分在本页核对，上游局域代数和混合 Ward 均作为输入。这里没有得到无条件的 $R=0$。

## 前提与结论

使用伸缩不变概率直积分的三维应力真空谱。几何坐标为 $2du\,dv-dy^2$，$W=\{u<0<v\}$，$a=P_u,b=P_v$，$2ab=M^2+k^2$。应力谱权为 $db\,dk\,dM/b$。在 $T_{vv}$ 的 $c_T$ 通道及 $T_{yv}/b=M w-k c_T$ 的 $w$ 通道上，使用 [08 式 (7)](../../20261211-ising-c4-08-even-spectrum/parabola.md#投影比较) 的投影比较。记 $h_0,h_1$ 分别为半轴上 Neumann 和 Dirichlet 的 $-\partial_M^2$。在两通道分别有
$$
      \|bh J_j f\|\le C\|bh_j f\|,\qquad j=0,1 .
$$
对 $h$ 作尾积分即得。零通道略去。

设 $0\le R\le C b$，$R\le C bh$，与 $b,h$ 强对易，推进权一。假设 $e^{isR}$ 对 $s\ge0$ 保持正楔和给定的正截锥代数，$s\le0$ 保持反楔和反截锥代数。这里截锥包括沿 $v$ 严格向内平移的截锥，每个紧支楔内测试均可置入其中。由 [metric](../metric.md) 的楔包含加上与 $b,Y,h$ 的强对易和截锥**代数**模平移可得所需包含。实空间包含单独不能替代该项。

$A,C$ 是分别紧支于正反楔的有界自伴测试，先作 Poincaré 磨光，取 $x=A\Omega,c=C\Omega$。另假设下节的未微分混合推进 Ward 成立。若 $I=\langle c,Rx\rangle\ne0$，则对于 $P_j=\mathbf1_{[2^j,2^{j+1})}(a)$，
$$
   \boxed{\displaystyle
    \liminf_{n\to\infty}\frac1n
      \sum_{j=0}^n 2^{j/2}\|P_j R c\|^2>0 .}                    \tag{1}
$$
相同结论对 $x$ 也成立。于是当局域磨光测试复张成稠密时，任一满足左端为零的该类 $c$ 均有 $Rc=0$。特别地，若一族这样的 $c$ 使 $Rc$ 的复张成稠密于 $\overline{\operatorname{Ran}R}$，便可消去 $R$。一个充分条件是 $Rc\in\operatorname{Dom}(1+a)^{1/4}$，更弱的充分条件是 $2^{j/4}\|P_jRc\|\to0$。

## 只用单侧包含的混合变分

内积右线性，$\mathcal C(\eta,z)=\langle\eta,z\rangle-\langle z,\eta\rangle$。沿用 [OpenAI 第 3 节](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/03-null-current.tex#L147-L275) 的实推进流
$j^\mu=vT^\mu{}_v-uT^\mu{}_u$，取 $\rho=\sigma((u+v)/(\varepsilon w(u,y)))$，$w$ 光滑正且在无穷处一次齐次，与 $\sqrt{1+u^2+y^2}$ 可比。光滑阶跃 $\sigma$ 的导数紧支，$\varepsilon$ 充分小，使负半片与反截锥、正半片与正截锥类空，中心窄片与两个固定紧支测试均类空。此处使用截锥严格向内的 $v$ 平移提供正余量。取实光滑紧支 $\chi$ 在原点附近为一，$F_L=\chi(u/L,y/L)d\rho$，$J=j(F_L)\Omega$。负阶跃 $\theta_-$ 在 $u\le-2\delta$ 取一，$u\ge-\delta$ 取零，固定形状缩放。令 $\theta_+(u)=\theta_-(-u)$，$J_\pm=j(\theta_\pm F_L)\Omega$，$J_\circ=J-J_--J_+$。

使用的混合 Ward 是对每对固定 $A,C$、充分大 $L$ 和充分小 $\delta$，
$$
 \langle C_s\Omega,Bx\rangle=\mathcal C(J_-,A C_s\Omega)
                     \quad(s\le0),\qquad
 \langle Bc,A_s\Omega\rangle=-\mathcal C(J_+,C A_s\Omega)
                     \quad(s\ge0) ,                               \tag{2}
$$
其中 $B$ 为推进，$D_s=e^{isR}D e^{-isR}$。这两式对应四维稿上述链接的未微分引理。输入涉及紧支原多项式的物理 Ward、实空间稠密和从属算子闭包。没有要求一般有界局域算子与未涂抹应力的强对易子。

$Z=Ac=Cx$，$Z_{C'}=A iRc$，$Z_{A'}=C iRx$。由 $R\le C_0 b$ 和强对易，$Z,x,c\in\operatorname{Dom} R$。对 $s\ge0$，有
$$
       C A_s\Omega=A_s C\Omega=e^{isR} A e^{-isR} c .
$$
取右导得 $Z_{C'}+Z_{A'}=iR Z$。这一步只需正楔包含。对 (2) 第一式取左导，第二式取右导，相加得到
$$
 \begin{aligned}
 I&=\mathcal C(J_-,Z_{C'})-\mathcal C(J_+,Z_{A'})\\
  &=-\mathcal C(J_+,iR Z)+\mathcal C(J,Z_{C'})
                          -\mathcal C(J_\circ,Z_{C'}).             \tag{3}
 \end{aligned}
$$
左端由 $e^{itB} R e^{-itB}=e^tR$ 在 $c,x$ 间取弱导数得到，$R$ 在带 $b$ 图范数下有界，Poincaré 磨光保证所需导数。保留 $J_-$ 而反向代入即可对换窄条作用端。

## 面与远盖

固定 $L$，$\delta\downarrow0$。由守恒，$J_+$ 分解为
$$
   B_{L,\delta}=-\int\theta_+'\chi_L\rho\,j_v\Omega,\qquad
   -E_{L,\delta}=-\int\theta_+\rho\,
         ((\partial_u\chi_L)j_v-(\partial_y\chi_L)j_y)\Omega .
$$
可直接在 $b>0$ 的分布上作 Fourier 分部积分。$\rho,v\rho$ 的 $v$ 变换在此分别是 $b^{-1}, b^{-2}$ 乘大 $b$ 快降的符号。下文给出两项乘 $b$ 后均平方可积，故等式在 $b J_+$ 的 Hilbert 空间中成立，不必单独赋予 $E$ 在 $b=0$ 的值。使用 $R/b$ 的有界延拓。

守恒给 $T_{uv}$ 为 $(ab,k^2)c_T,kMw$ 的线性组合。面项中的 $c_T$ 系数由有界符号及 $\delta(M^2+k^2)/b$ 乘有界符号组成，$w$ 系数为 $\delta k M/b$ 乘有界符号。令 $m=M^2$，各符号的 $q=0,1,2$ 阶 $m$ 导数上界为
$$
 C_{L,N}(\delta/b)^q (1+b+|k|+\delta a)^{-N}.
$$
这是先换 $u=\delta s$ 再分部积分，$q$ 次求导只添 $(is\delta/(2b))^q$。前者偶延拓，后者奇延拓。由
$$
 -\partial_M^2(M^j f(m))
   =-M^j\big((4j+2)f'(m)+4m f''(m)\big),\qquad j=0,1,
$$
和 $\delta |k|M/b\le\delta a$，每一项作用 $bh_j$ 后界为 $C_{L,N}\delta(1+b+|k|+\delta a)^{-N}$。因此
$$
 \|R B_{L,\delta}\|^2\le C_L\delta^2
 \int\frac{db}{b}\,dk\,dM\,(1+b+|k|+\delta a)^{-2N}
   \le C'_L\delta^{3/2}.                                           \tag{4}
$$
最后令 $M=\sqrt{b/\delta}\,s$，余下的 $b^{-1/2}$ 在原点可积。

远盖先按 $L$ 缩放。因 $j$ 的量纲二，流全积分量纲零，$b$ 提供因子 $L^{-1}$。在缩放后的固定环带，法向含阶跃的积分有界于 $C(1+a)^{-1}$，若乘 $u$ 则有界于 $C(1+a)^{-2}$。这是相应的一阶、二阶导数 $L^1$ 界，$u\theta_+''$ 的 $L^1$ 界由宽度相消。切向求导后同样成立。应力指标 $u,y,v$ 的权分别至多 $a,\sqrt{ab},b$。故未乘 $b$ 的 $j_v,j_y$ 两个系数上界分别为
$$
      C_N(1+a)^{-1}\tau_N,\quad
      C_N(1+a)^{-1}\sqrt{a/b}\,\tau_N,
      \qquad \tau_N=(1+b+|k|)^{-N}.
$$
乘 $b$ 后的平方可积性只需
$$
 \int\frac{db}{b}\,dk\,dM\,\tau_N^2
       \frac{b^2+b a}{(1+a)^2}
 \le C\int_0^\infty (b^{3/2}+b^{1/2})(1+b)^{1-2N}db<\infty .
$$
这里利用 $\int_0^\infty(1+a)^{-1}dM\le C\sqrt b$。从而 $\|R E_{L,\delta}\|\le C/L$，一致于 $0<\delta<1$。以上积分均可先限制在 $b$ 远离零的紧带。全流 $J$ 由守恒把 $\rho$ 换成在 $d\chi_L$ 附近相同的整尺度形状，故为固定应力向量的酉伸缩，谱无零动量原子给 $J\rightharpoonup0$。

## 窄条与二进带

固定 $I\ne0$。先选 $L$ 大到 (3) 中全流和远盖各至多 $|I|/8$，再用 (4) 选 $\delta$ 充分小。得到
$$
         |\mathcal C(J_\circ,A iRc)|\ge |I|/2 .                    \tag{5}
$$
置 $P_{-1}=\mathbf1_{[0,1)}(a)$。由 $u$ 支宽 $O(\delta)$，$J_\circ$ 的每个波系数上界为
$$
        C_{L,N}\delta(1+a)(1+\delta a+b+|k|)^{-N}.
$$
其中 $uT_{uu}$ 项有额外 $\delta$ 吸收一个 $a$，所需 $b$ 次幂由快降吸收。在 $a<2^{j+1}$ 先积分 $0\le M\le 2\sqrt{2^j b}$，再积分 $k,b$，得到
$$
   \|P_j J_\circ\|\le C_{L,N}\delta\,2^{5j/4}
                (1+\delta 2^j)^{-N},\qquad j\ge-1.                 \tag{6}
$$
低带常数已放大。乘 $(1+a)^{-1/4}$ 后范数一致有界且弱趋零。

写 $d_j=2^{j/4}\|P_j A iRc\|$，$\delta=2^{-m}$。由 (5) 与 (6)，一切充分大 $m$ 均有
$$
    c_0\le \sum_{j\ge-1} K(j-m)d_j,qquad
    K(t)=2^t(1+2^t)^{-4}.
$$
当 $m\le n/2$ 时，$j>n$ 的和由 $d_j\le C 2^{j/4}$ 一致趋零。对剩余卷积用 $\ell^1*\ell^2\to\ell^2$，得 $\sum_{j=-1}^n d_j^2\ge c_1 n$ 对所有大 $n$ 成立。

最后把 $A$ 移出。对 $|j-l|\ge2$，两个谱带相距至少 $c 2^{\max(j,l)}$，故
$$
    \|P_j A P_l\|\le C 2^{-\max(j,l)}\|[a,A]\| .
$$
例如 $j>l$ 时积分 $e^{-ta}P_j[a,A]P_l e^{ta}$ 即得。其对 $iRc$ 在 $j$ 带的总贡献乘 $2^{j/4}$ 后至多 $C(1+j)2^{-3j/4}\|Rc\|$，平方可和。近三带由 $\|A\|$ 控制，因而 $\sum_{j=-1}^{n+1}2^{j/2}\|P_j Rc\|^2\ge c_2 n-O(1)$，得 (1)。

## 边界

(1) 仍允许 $R$ 把每个非零输出都送到临界尾。由 $R\le Cb$ 或与 $h$ 强对易，尚不能推出 $a$ 正则性。上面固定的 $L$ 和 $\delta$ 门槛依赖两个紧支测试。把 $c$ 换成反截锥实空间任意向量时，第二条 (2) 以 $C$ 为固定的紧支端，不能仅凭 $b$ 图范数稠密转移到该极限。特别地，取 $c=(R/b+\epsilon)^{-1}c_0$ 后虽使 $(R+\epsilon b)c$ 正则，仍需处理真实 $b$ 平移的面项及固定端的扩大。
