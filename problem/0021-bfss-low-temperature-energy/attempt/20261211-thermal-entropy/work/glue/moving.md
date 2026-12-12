# 九维移动中心与任意块数的统一上界

此处将[共线谱块](separate.md)的上界推广到任意分裂方向。允许 $k$ 随 $N$ 增长，不预先规定中心的上界或最小间距与最大间距之比。结论只涉及以下指定的法向管。不能用这些管直接覆盖所有红外位置。构造和主估计来自本次 `kinetic` 子代理。

## 区域

固定大小分拆 $\mathbf n=(n_1,\ldots,n_k)$，$\sum_a n_a=N$。对九维向量 $r_a$，令
$$
 D_i=\bigoplus_a r_{a,i} I_{n_a},\qquad
 \sum_a n_a r_a=0,\quad |r_a-r_b|>R\quad(a\ne b).
$$
写 $Y=A+Z$，各 $A_{a,i}$ 为无迹 Hermitian 内块，$Z_i$ 只含跨块，要求
$$
 (r_a-r_b)\cdot Z_{ab}=0,\qquad
 b(Y)=\max_i\|Y_i\|_{\rm op}<L .
\tag{1}
$$
取所有 $D+Y$ 的酉共轭为 $\Omega_{\mathbf n}(L,R)$。以下 $L\ge1$ 固定，$R\gg L$。块数多时，(1) 是**整个法向矩阵**的算符范数墙。$Y$ 正是全部中心和跨块轨道底流形的法向量。$n_a=1$ 时对应相对内部空间取一维，能量零。

### 单射与体积

若同一位置有两个表示 $D+Y=g(D'+Y')g^*$，则 $W_i=D_i g-gD'_i$ 满足 $\|W_i\|\le2L$。将 $W$ 作用在一个 $D'$ 色块内任意单位向量，得对应中心到某个 $r_a$ 距离至多 $6L$。反向同理，$R>12L$ 时唯一配对。到匹配块外的投影范数至多 $6L/(R-6L)$，所以匹配块间投影单射，反向也成立，维数相等。只余同维标签重排。

对角右乘块酉令 $g_{aa}\ge0$。置 $Q=\sum_i\|W_i\|_2^2$。有
$$
 Q=\sum_{a,b}|r_a-r'_b|^2\|g_{ab}\|_2^2
 \ge c\left(R^2\|g-I\|_2^2+\sum_a n_a |r_a-r'_a|^2\right).
$$
跨块项因 $R-6L$ 控制 $\sum_{a\ne b}\|g_{ab}\|_2^2$，且 $\sum_a\|I-g_{aa}\|_2^2$ 至多等于该和。匹配块最小奇异值有一致下界，给出第二项。现将 $W g^*$ 分为 $W+W(g^*-I)$，$W=[D,g]+g(D-D')$。法向配对使 $[D,g]$ 和 $D-D'$ 两项分别消失。余项由 HS 乘积和 $\|Y_i\|\le L$ 估计，得
$$
 |\langle Y,D-gD'g^*\rangle|\le C L Q/R .
$$
另一表示同理。两者相减用同一位置等式得 $Q\le C' LQ/R$，故当 $R$ 足够大时 $Q=0$。不同分拆类型的区域也互不相交。

在[管坐标证明](../relative/tube.md)中将 $\mathcal A$ 换成所有中心变化，$\mathfrak m$ 取全部跨块反 Hermitian 生成元，$O_DK=[K,D]$。此时 $\Gamma=O_D^*O_D\ge R^2$。形算符的同一分块式给 $\|S_Y\|\le C L/R$。故有局部光滑坐标和体积
$$
 \mathcal J=\det\mathcal P/(\det\Gamma)^{1/2},\qquad
 \mathcal P=\Gamma+\operatorname{sym}(O_D^*O_Y)-O_Y^*P_{\mathcal A}O_Y
 \ge\Gamma/2,
$$
略去常数。可用带标签的中心空间作有限覆盖，拉回后除以覆盖次数的平方根为等距，去掉置换对称性只增大迹。物理态在各中心纤维上仍需对块群等变。

### 动能下界

垂直动能去掉密度后的标量修正是
$$
 (2N)^{-1}\left(\tfrac12\Delta^v\log\mathcal J+
                       \tfrac14|\nabla^v\log\mathcal J|^2\right).
$$
对单位法向 $H$，$\mathcal P''=-2O_H^*P_{\mathcal A}O_H$，且
$$
 \left|\operatorname{Tr}\mathcal P^{-1}\mathcal P''\right|
 +\|\mathcal P^{-1/2}\mathcal P'\mathcal P^{-1/2}\|_{\rm HS}^2
 \le C R^{-2}\|O_H\|_{\rm HS}^2\le C N/R^2.
$$
后一步用全伴随平方和。按法向正交基求和后，$\Delta^v\log\mathcal J\ge-C N^3/R^2$。所以垂直 Laplacian 可完整保留，代价 $C N^2/R^2$。不能在这里先把垂直动能降成固定比例，因任意高频的零点能尚未相消。

水平部分可先按形算符比较付固定因子，再用[整体密度导数界](../relative/tube.md#密度的梯度)的同一证明，$|\nabla^h\log\mathcal J|\le C N^{3/2}/R$。去掉半密度，留至少固定 $c>0$ 倍的裸水平动能，代价 $C N^2/R^2$。丢掉其轨道部分，中心导数是欧氏中心度量 $\sum n_a |d r_a|^2$ 下的法向联络导数。平行移动不改变 $A$，只将每个 $Z_{ab}$ 的八个复方向在 $(r_a-r_b)^\perp$ 中正交平移。保持完整环境费米标架时中心方向没有费米联络。

## 真实界面项

记 $d_{ab}=|r_a-r_b|$，$e_{ab}=(r_a-r_b)/d_{ab}$。每个跨块在空间方向上由 $U_{ab}Z=e_{ab}\wedge Z$ 等距嵌入二形式，约定二形式按 $i<j$ 求和。将交换子的跨块部分写成
$$
 U d Z+[\![A+Z,A+Z]\!]_{\rm cross},
 \qquad B=U^*[\![A+Z,A+Z]\!]_{\rm cross}.
$$
双括号为 $([Y_i,Y_j])_{i<j}$，矩形分量按上下两个方向计 HS 度量，输出对易子为反 Hermitian。$|B|\le C L|Z|$，因 $\max\|A_i\|\le L,\ \max\|Z_i\|\le2L$。对角块势损失按[共线估计](separate.md#统一下界)至多 $CNL^2|Z|^2$，常数不依赖 $k$。

跨块谐振子取各自 $d_{ab}$，在实法向坐标置 $\mathfrak a=\nabla_Z/\sqrt N+\sqrt N d Z$，$Q_d=\mathfrak a^*\mathfrak a/2$。横向交叉项的形式为
$$
 N\langle d Z,B\rangle
 =\sqrt N\,\operatorname{Re}\langle B,\mathfrak a\rangle_{\rm form}
                       +\tfrac12\operatorname{div}_Z B .
$$
即以任意紧支波函数测试时，第一项右边为 $\sqrt N\operatorname{Re}\int\langle B\psi,\mathfrak a\psi\rangle$。散度为零。确实 $Z$ 的二次跨块项通过第三色块，不含被取导数的本矩形变量。线性项中，将该对的 $e_{ab}$ 选为第一轴，$B_{ab,j}=A_{a,1} Z_{ab,j}-Z_{ab,j} A_{b,1}$ 的实散度是左右块迹的线性组合，二者都为零。故混合项下界为 $-Q_d/4-CNL^2|Z|^2$。这一步不需要 $d_{\max}/d_{\min}$ 有界。

纵向费米海可对每个矩形对用 $\Gamma(e_{ab})$ 分别选取，在该对支付 $-8d_{ab}n_a n_b$，恰抵消相对振子的全零点。剩余费米数至少按 $d_{ab}$ 计能。$F(A)$ 的跨块费米部分中，平行 $e_{ab}$ 的项有海常数零（内部块无迹）和范数受 $C L\mathcal N_F$ 控制的保数项。正交部分只含配对项，按[配对界](separate.md#统一下界)以 $R\mathcal N_F/4+C L^2 N^2/R$ 控制。此处取向相关的费米基只是固定中心后的形式估计，未沿中心微分该基。$F(Z)$ 用同文式 (3)。最后按每实坐标 $N z^2\le2 d^{-2}(Q_d^{\rm single}+d/2)$ 逐项吸收负项。得
$$
 H_{N,m}\ \ge\
 H_{\rm ctr}^{\nabla}
 +\sum_a f_a^{1/3}H_{n_a,m/f_a^{1/3}}^{\rm amb,(a)}
 +c R(\mathcal N_B(r)+\mathcal N_F(r))
 -C N^2\big((1+L^2)/R+1/\sqrt R\big),
\tag{2}
$$
其中 $f_a=n_a/N$，$H_{\rm ctr}^{\nabla}$ 保留固定比例的中心联络动能和完整中心质量势。$\mathcal N_B$ 是各对频率 $d_{ab}$ 的激发数之和。与[共线式 (5)](separate.md#用一次电荷控制内部)完全一样，$\sum_a\mathsf j_{n_a}\le\mathcal N_B+\mathcal N_F$。

## 热核分离

在 (2) 中先支付任意固定 $l\sum_a f_a^{1/3}\mathsf j_{n_a}$（只对需要的内块），外部激发代价还可留 $cR/2$。再放宽残余群，去掉纤维的 $L$ 墙，中心仍限在分离开集取 Dirichlet 条件。此时内部项与中心、外部项分离。用 Golden–Thompson 分开 $H_{\rm ctr}^{\nabla}$ 和 $cR(\mathcal N_B+\mathcal N_F)/2$。前者的热核在纤维空间算符范数中由无联络的同一标量热核支配。具体地，联络作欧氏旋转，保留频率一的 $Z$ 振子每个总数有限维子束，费米子取固定全标架。逐个有限维子束可用沿 Dirichlet Brownian 桥的酉平行输运，范数至多一，或对热方程用 $|d|u||\le|\nabla u|$ 比较。正交直和保持上界。标量热核再由全中心空间的有质量振子核支配。点态外部指数的迹只依赖激发数的重数。若需证明迹有限，可将其正平方根乘中心半时间核，按 HS 范数平方积分，中心半群性质给相同对角核估计。

因此中心振子和相对中心费米模在固定质量、逆温下至多给 $O_{m,\beta}(k)$ 的对数项，外部激发给归一化压力至多 $C e^{-c\beta R}$（$\beta R$ 足够大）。$O(k)$ 对 $k\le N$ 在秩极限中消失。

## 任意微小块分拆

设 $\Omega_{\le\alpha}$ 为所有 $\max_a f_a\le\alpha$ 的这种管的并，$p_{\le\alpha}^{\rm tube}$ 为该并的归一化 Dirichlet 热压。取任意固定 $0<\mu\le1$，先将每个内块的**物理坐标质量**补到至少 $\mu$，总损失至多 $C\mu^2 L^2N^2$。不对微小块付荷罚项，直接放宽为环境迹。单块有
$$
 \|F_{n_a}(A_a)\|\le C n_a^{3/2}|A_a|
    \le N\mu^2 |A_a|^2/4+C n_a^3/(N\mu^2).
$$
保留内块物理动能系数 $1/(2N)$，故余下振子频率为 $\mu/\sqrt2$。所有无序分拆的数目至多 $2^N$，不同分拆管不交。于是对固定 $\beta$，
$$
 \limsup_{m\downarrow0}\limsup_{N\to\infty} p_{\le\alpha}^{\rm tube}
 \le C_\beta\big(\mu^2 L^2+
          \alpha(1+|\log\mu|)+\alpha^2/\mu^2
          +(1+L^2)/R+R^{-1/2}+e^{-c\beta R}\big).
\tag{3}
$$
用到了 $\sum f_a^2\le\alpha,\ \sum f_a^3\le\alpha^2$。这里外质量趋零在秩极限以后。固定 $L$ 依次令 $R\to\infty,\ \alpha\downarrow0,\ \mu\downarrow0$，上界为零。

## 固定比例以下的分拆

更精细地，固定 $0<\alpha<1$，有
$$
 \limsup_{L\to\infty}\limsup_{R\to\infty}\limsup_{m\downarrow0}
       \limsup_N p_{\le\alpha}^{\rm tube}
 \le\sup_{\substack{f_a>0,\,\sum f_a=1\\ \max f_a\le\alpha}}
                   \sum_a f_a^2 P^+(\beta f_a^{1/3}).
\tag{4}
$$
右边取有限分拆。证明时对 $f_a<\epsilon$ 的块用 (3) 的粗界，代价中 $\alpha$ 可换 $\epsilon$。其余至多 $1/\epsilon$ 个块，在 (2) 支付荷罚项，按[一次荷式 (4)](../linear/result.md)用内部固定质量 $\mu$ 和逆温 $\beta f_a^{1/3}$。此处可以先给所有块添物理质量 $\mu$，再对大块将缩放后的质量 $\mu/f_a^{1/3}$ 降至 $\mu$，仍为下界。对固定 $\epsilon,\mu$ 逆温在正紧区间内，故按秩一致。取 $R\to\infty$ 后令 $l\to\infty$。固定内质量的压力按逆温在该区间等度连续，可沿有限多个比例的收敛子列取上包络，再以去质量的 $P^+$ 放大。用非负的 $P^+$ 把缺失比例补成若干个不超过 $\alpha$ 的小块。固定 $L,\mu$ 先让 $\epsilon\downarrow0$，再令 $\mu\downarrow0$，最后移走 $L$，即得 (4)。

若 $a_+=P^+(\infty)>0$，对 $\beta f_a^{1/3}\le B$ 的项用[等分式 (5)](envelope.md#连续性与缩放)给的 $P^+(u)\le C_B u^{-3}$，其和至多 $C_B\beta^{-3}$。其余用 $P^+(B)\sum f_a^2\le\alpha P^+(B)$。先 $\beta\to\infty$ 后 $B\to\infty$，故 (4) 的低温上界至多 $\alpha a_+<a_+$。这个推论以正残余的假设为前提。式 (3) 则不需这样的假设。
