# 两根开启边对完整连通剪切的负贡献

取[原单位方格、两枚分离正磁窗和两种配对](cut-pairing-coefficient.md)，仍以 $[F]=\gamma\sum_{x,y,z}\omega_{yz}(F_+-F_-)$ 记整面差，$W_1=[s]$。每条面对角的两端记为下 $b$、上 $c$；该方格的另一枚**下层**顶点记为 $w$。在两份原电流的重数之和 $m$ 上取事件
$$
    E=\{m_{bw}=m_{wc}=2,\quad m_e=0\ \text{对其余四根 }e\ni w\}.
$$
此条件只读六根边的实际总重数，逐图保证两近根接通。令 $H=\mathbb Z^3\setminus\{0\}$，
$$
 C_\star=\Big\langle\cosh\big(\beta_c\sum_{i\sim0}\sigma_i\big)\Big\rangle_H,
 \quad B=\beta_c^4/C_\star^2,\qquad F_i(v)=\langle\sigma_i\sigma_v\rangle_H .
$$
在正经典子列上，$E$ 承担的**完整四点累积量**有严格负的整面系数，
$$
 [\kappa_4(E)]=-2B\,k_R^2 W_1+o(\delta_R),\qquad
              \cosh^2\beta_c\le k_R\le C_\star .                     \tag{1}
$$
$k_R$ 是下文在原磁窗上定义的穿孔二点偶极幅度。因而即使此幅度有多个聚点，系数仍与零严格隔开。与[同一方格上归并到一点的标记事件](cut-pairing-coefficient.md)相比，此处从真实并图的一种未加标记的局部重数直接得到 (1)。

## 在拐点逐色用奇偶守恒

在有限自由盒中令 $H_w=G\setminus\{w\}$。在 $w$ 无源，因此每一种颜色在两根保留边的奇偶必须相同。若第一种颜色为偶，逐边两种分配 $(0,2),(2,0)$ 相加给 $\beta_c^2$；若第一种颜色为奇，只能是 $(1,1)$，也给 $\beta_c^2$。两边同时为偶时，删去它们后维持原源配对，同时为奇时交换两近根。对两种源配对 $i=1,2$ 都得到
$$
 g_i p_i(E)=B_w\big(G_{H_w}(b,z)G_{H_w}(c,y)
                      +G_{H_w}(c,z)G_{H_w}(b,y)\big),\qquad
 B_w=\beta_c^4(Z_{H_w}/Z_G)^2 .                                     \tag{2}
$$
这里的 $Z$ 为归一化自旋计数或等价的无源电流配分和；对被删站积分给 $Z_G/Z_{H_w}\to C_\star$。式 (2) 是带并图事件的 switching 等式，其贡献为 $\kappa_4(E)=-2g_i p_i(E)$。在无限格左右两对角各沿 $q$ 重新编号，使 $w$ 是同一个下层站；它们的 $c=w+n$ 相同，而 $b=w-q,w+q$。整面差中相应的两点部分等于
$$
 J=\gamma\sum_{w,y,z}\omega_{yz}
     [D_q(z-w)F_n(y-w)+D_q(y-w)F_n(z-w)],\qquad D_q=F_{-q}-F_q .
                                                                         \tag{3}
$$
故 $[\kappa_4(E)]=-2B J$。固定两磁端时可先沿完整 $q$ 线在有限端点重排。磁腿乘积趋零，且重排后 $D_q$ 多一格差，远尾可和；在原方形截断的侧边，两个乘积的 $O_R(l^{-2})$ 上界乘 $O(l)$ 行亦趋零。

## 穿孔偶极的放大系数

令 $D_q^0(v)=G(v+q)-G(v-q)$。当 $v_q\ne0$ 时
$$
           \cosh^2\beta_c\le D_q(v)/D_q^0(v)\le C_\star .             \tag{4}
$$
在穿零点的 $q$ 镜上，对原图的奇二点先展开从 $\pm q$ 开始的奇电流分量，再删去该分量和镜像，余图记为 $G_V$。零点处于固定面；两个 $q$ 邻点都被删去，另四个邻点在固定面上。由[固定面的分量删图公式](reflected-ursell-response.md)，将原二点差乘删去零点所有入边的 Gibbs 因子，再除去其真空均值，给比值
$$
   C_\star\,\mathbb E_V\!
    \left[\Big\langle\cosh\big(\beta_c\sum_{i\sim0,\ i\in G_V}\sigma_i\big)
                                 \Big\rangle_{G_V\setminus0}^{-1}\right].
$$
这个插入也可在原图直接写为 $D_q(v)=C_\star\langle(\sigma_{-q}-\sigma_q)\exp[-\beta_c\sigma_0\sum_{i\perp q,i\sim0}\sigma_i]\sigma_v\rangle$：自旋差不为零时，另两个邻点在指数中的贡献恰好相消。固定面余图的 $\cosh$ 平均至少为一，至多为 $H$ 中只取四个固定面邻点的 $C_4$，由正 Walsh 系数和 GKS 得出。展开另两个方向的边，空的选择已给 $C_\star\ge\cosh^2\beta_c\,C_4$。镜反射处理另一侧，从而证 (4)。

用实际两磁窗取
$$
 k_R=\frac{\sum_{x,z}g(x/R) f(z/R)D_q(z-x)}
                 {\sum_{x,z}g(x/R) f(z/R)D_q^0(z-x)} .
$$
这里 $x$ 遍历上磁窗，不再表示切面锚。分母有固定符号；正经典子列下其磁归一化极限为非零的原切向偶极。逐项用 (4) 给 (1) 的两个幅度界。由于上式中的局部因子是有界固定面记录，[正经典二点下的固定面偶极引理](longitudinal-slab-cancellation.md)说明，对任意子列可进一步抽取 $k_R\to k$，此时 $(R/a_R)D_q(\lfloor Rv\rfloor)$ 在分布意义下趋于 $2k\partial_q K(v)$，其中 $K(v)=c_*/|v|$、$a_R=\chi_R/R^3$。更具体地，先从引理取一枚分布聚点，再用上式的两窗比值识别同一个 $k$。立方对称给其它坐标轴同一系数。普通磁腿满足 $F_i(v)/G(v)\to m_\star>0$，所有单位 $i$ 共用此值。固定删星因子与 $\sigma_i$ 的乘积是固定有限奇自旋多项式，可用[普通单磁流的局部比值](magnetic-source-neighborhood.md)。严格正性也可独立核查：删点图上从邻点 $i$ 到任一其它邻点均有固定有界长路。原图删去 $0$ 前的 Simon–Lieb 不等式从远端进零点，将 $G(v)$ 上盖为常数乘 $\sum_{j\sim0}F_j(v)$；由 GKS 沿上述路，每一项至多为常数乘 $F_i(v)$。这些磁核与光滑窗的卷积在宏观紧集一致收敛，见同一偶极引理。

## 消去下层锚带来的标量项

写 $F_n=S_n-D_n/2$，其中 $S_n=(F_n+F_{-n})/2$，$D_n=F_{-n}-F_n$。在 (3) 中，$D_qD_n$ 两个放置的系数均为 $-1/2$。用两条穿孔偶极的分布极限，卷积后再在切面作 Riemann 和，得到这两项的 $J/\delta_R$ 极限为
$$
  -2\gamma k^2\int g(Y)f(Z)\,dYdZ
    \int_{X_n=0}(Y_n Z_q+Z_nY_q)\,d^2X=k^2W_* .
$$
这里 $Y_i=\partial_i K(X-Y), Z_i=\partial_i K(X-Z)$，$W_*$ 是[原 Wick 项的整面积分](cut-pairing-coefficient.md)。$D$ 的定义以远端减锚为自变量，两条腿同时变号，乘积的符号如上。

对于 $D_q S_n$ 的两个放置，设其原窗和在下层为 $J_-$，在上层为 $J_+$。以切面中垂的 $q$ 反射及物理 $n$ 反射同时交换两窗。穿孔固定随锚变换，$D_q$ 对这次变换为奇，$S_n$ 为偶；故 $J_-=-J_+$。将 $(J_--J_+)/2$ 中的上层锚平移回下层，两窗的乘积权只余沿 $n$ 一格的共同平移差。它是 $1/R$ 乘有限项，每项均含一枚光滑差商窗，两个磁端的放置仍须相加。经此 $1/R$ 后可以直接取领先的普通腿和偶极腿极限。对于每一对得到的光滑窗 $u,v$，极限的逐行积分正比于
$$
             \int_{\mathbb R}\partial_{X_q}[(K*u)(X)(K*v)(X)]\,dX_q=0.
$$
这一抵消将整层的 $D_q S_n$ 贡献压为 $o(\delta_R)$。为核查外区，距两窗中心投影 $l\gg R$ 时，由 (4)、GKS、原磁梯度和滑动红外，点腿分别受 $C\delta_R/l^2$（偶极）与 $C\delta_R/l$（普通）上盖。[磁腿的固定阶格差界](translation-current-estimate.md) 在 $l>MR$ 的二倍壳求和，偶极乘偶极在原单位内至多 $C\delta_R/M^2$，标量项在移出测试的 $1/R$ 后至多 $C\delta_R/M$。紧集上两窗至锚有固定法向缓冲。这样可先取格距极限再扩大切盘。每个正经典子列的聚点都给 $J/\delta_R-k_R^2W_1/\delta_R\to0$，得到 (1)。在 $\delta_R\to0$ 的分支，同样的原格绝对值界只给 $J=O(\delta_R)$。

## 无色事件在回避概率方向差中的符号

令 $p^\circ=2B m_\star^2$。两外端在整个切面离 $w$ 至少 $cR$，由 (2) 的单磁比值，两个 $p_i(E)=p^\circ+o(1)$ 在原窗与全切面上一致成立。$p^\circ$ 为一个严格正的局部概率。写 $\bar p_E=(p_1(E)+p_2(E))/2$，$Q(E)=\bar p_E d^2/s$。逐面元精确有 $\kappa_4(E)=-s\bar p_E+Q(E)$。在[原方格共同确定权及 (3)、(9)](cut-pairing-coefficient.md)中用 $\bar p_E-p^\circ=o(1)$，得
$$
\begin{aligned}
 2\gamma\sum_{x,y,z}\omega_{yz}\widehat G_y\widehat G_z
      (\bar p_{E,-}-\bar p_{E,+})
 &= -[Q(E)]+[\kappa_4(E)]+p^\circ W_1+o(\delta_R)\\
 &=-\big(p^\circ/3+2B k_R^2\big)W_1+o(\delta_R)
\end{aligned}                                                        \tag{5}
$$
于正经典分支。第二步用 $[Q(E)]=p^\circ[Q]+o(\delta_R)$、$[Q]=\frac43W_1+o(\delta_R)$；第一式减去常数 $p^\circ$ 后，两取向的共同权误差有 $o(\delta_R)$ 的绝对上盖。于是这六根边的无色并合在真正的整面角向差中承担严格负的份额。若完整 Ward 匹配成立，其余事件必须在原角向条件中补回 (5) 的量并提供所需接触；对补事件的阶一系数仍无估计。

## 恢复这两根边的所有原重数

令 $E_{\rm turn}$ 只规定 $w$ 处的并图支撑：恰好 $bw,wc$ 两根边开启。两条开启边的总重数因 $w$ 无源而同奇偶。设 $E_e,E_o$ 为正偶及奇两种情形，定义
$$
 B_e=\sinh^4(\beta_c)/C_\star^2,\qquad
 B_o=(\sinh(2\beta_c)/2)^2/C_\star^2 .
$$
对 $E_e$，每条边上两色都奇的权和为 $\sinh^2\beta_c$，都偶且开启的权和为 $\cosh^2\beta_c-1$，二者相等。于是 (2) 用 $B_e$ 替代 $B$ 即得整个 $E_e$ 的权。对 $E_o$，每条边的一奇一偶权和为 $\cosh\beta_c\sinh\beta_c$；在 $w$ 守恒迫使两条边在同一种颜色上为奇。删星后，两条外磁腿的近根同时在 $b$ 或同时在 $c$，故恰有
$$
 g_i p_i(E_o)= B_o\{F_{b-w}(z-w)F_{b-w}(y-w)+F_n(z-w)F_n(y-w)\}.           \tag{6}
$$
重新编号到同一个 $w$ 后，$c=w+n$ 的乘积逐项相消。$b$ 项在两方向的差为 $D_q(z-w)S_q(y-w)+D_q(y-w)S_q(z-w)$，其中 $S_q=(F_q+F_{-q})/2$ 对 $q,n$ 镜均偶，在分离区相对于普通 $G$ 同样趋于 $m_\star$。因此 (3) 之后对 $D_q S_n$ 的证明逐步适用：从下、上两相邻层的反对称性提出一个原窗法向格差，余下的极限是整根切线上的乘积导数积分，等于零。于正 Coulomb 分支得到
$$
 [\kappa_4(E_o)]=o(\delta_R),\qquad
 [\kappa_4(E_{\rm turn})]=[\kappa_4(E_e)]+o(\delta_R)
                         =-2 B_e k_R^2 W_1+o(\delta_R).              \tag{7}
$$
于是只凭哪两根边开启，就有完整连通剪切的严格负读数。其整个首项都可以定位到两边总重数为正偶的原构形。两种奇偶情形各自的远端概率为 $p_j^\circ=2B_jm_\star^2$ 加一致 $o(1)$，$j=e,o$。令 $A(E)$ 表示 (5) 左侧的共同权角向读数，则
$$
 A(E_o)=-\tfrac13 p_o^\circ W_1+o(\delta_R),\qquad
 A(E_{\rm turn})=-\left[\tfrac13(p_e^\circ+p_o^\circ)+2 B_e k_R^2\right]W_1
                   +o(\delta_R).                                    \tag{8}
$$
即使奇重数部分的完整连通读数已在 Ward 单位趋零，它对概率方向差的影响仍与 $W_1$ 同阶。完整匹配所需的补事件有向读数由[整面条件 (6)、(9)](cut-pairing-coefficient.md)减去 (8) 给出。
