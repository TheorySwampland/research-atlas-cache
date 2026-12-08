# 用恰有两个带源分量的电流测整面通量

采用原切口、上端 $y$ 和下端 $z$。从面元删四条面键得 $H$，六个源为 $T=I\cup\{y,z\}$，$I=\{A,B,C,D\}$ 的下排为 $A,B$，上排为 $C,D$。记 $A_6=\langle\sigma_T\rangle_H$，$G_d=G_H(B,C)=G_H(A,D)>0$，$\pi=Z_H/Z_G$，并以 $\mathbb E$ 表示 $H$ 上六源配无源的双电流律。每个面元、每对磁端都用同一原磁权 $\gamma\omega_{yz}$。[六源公式 (9)](wrong-diagonal-turn.md)

给角标记 $e_A=e_D=1,\ e_B=e_C=-1$。对并图中含角 $i$ 的分量 $K_i$，记 $m_i=|T\cap K_i|$。定义
$$
 J=\sum_{i\in I}e_i\mathbf1_{m_i=2},\qquad
 N_{24}=\frac{\pi\gamma}{G_d}\sum_{x,y,z}\omega_{yz} A_6\mathbb E J .
$$
$J$ 只在六个源按 $2+4$ 分块时可能非零，其值是二源块所含角标记之和。若二源块为一个角与一枚磁端，$J=e_i$。若二源块为 $AD$ 或 $BC$，$J$ 分别为 $2,-2$；此时两磁端处在余下的同一个四源块。在一个六源块或三个二源块上 $J$ 均严格为零。与物理剪切的联系是
$$
 N_1=N_{24}+E_R,\qquad
 \frac{\pi\gamma}{G_d}\sum_{x,y,z}\omega_{yz} A_6
    \left|\mathbb E(L-J)\right|\le C\delta_R,\qquad
 L=\mathbf1_{B\leftrightarrow C}-\mathbf1_{A\leftrightarrow D},
 \quad \delta_R=\chi_R/R^2 .                                         \tag{1}
$$
因此沿整个弱分支，带原磁源的切面量可只用 $2+4$ 型、在全切面恢复到绝对 $o(1)$。式 (1) 先对每个面元及每对磁端的有向期望取绝对值，磁端邻域、切盘半径和 $\delta_R$ 的趋零速度都没有额外条件。正 Coulomb 分支上 $E_R$ 的完整阶一系数由原磁二点与三角单磁腿确定，见 (4)。

## 保持六源律的逐构形消去

令 $D_{ij}=\mathbf1_{i\leftrightarrow j}$。逐构形有
$$
                  2(L-J)=\sum_{i\in I} e_i(D_{iy}+D_{iz}).             \tag{2}
$$
按带源分量检验即可。全通时右边为零。在三组配对中，若两磁端同组则余下四角的两对同时是面对角或同时都不是；若两磁端各自配角，右边是这两个角的标记之和，恰为 $2L$。在 $2+4$ 型中，若二源块有一枚磁端则 $L=J=e_i$，每角恰接一枚磁端。若二源块含两枚磁端则两边均零。若二源块是两个角，$L=0$，四源块中的角各接两枚磁端，右边为 $-2J$。源外任意数量的无源分量均可保留。

对 (2) 的每个 $D_{iy}$ 在 $i,y$ 间换色，其权 $A_6\mathbb E D_{iy}=G_H(i,y)\langle\sigma_{I\setminus i}\sigma_z\rangle_H$。令
$$
 X_i(v)=\pi G_H(i,v),\quad Y_i(v)=\pi\langle\sigma_{I\setminus i}\sigma_v\rangle_H,
 \qquad [U,V]=U(z)V(y)+U(y)V(z).
$$
于是 $E_R=\gamma\sum\omega_{yz}\sum_i e_i[X_i,Y_i]/(2\pi G_d)$。这里只需单磁端的自旋矩。两道过键镜关于面元中心反射，以 $0,q,n,d=q+n$ 为四个字符，分别取右上角自旋的原磁腿投影 $K_\alpha$，乘 $(1-\sigma_A\sigma_B\sigma_C\sigma_D)/2$ 的同一投影记为 $M_\alpha$。$X,Y$ 的字符分量是 $u_\alpha(K_\alpha-M_\alpha)\pm M_\alpha$，其中 $u_0=e^{-4\beta_c}, u_d=e^{4\beta_c},u_q=u_n=1$。[四角字符表 (4)](face-merger-shear.md)

角标记正是 $d$ 字符，只留下 $\alpha+\eta=d$。对两个顺序一起求和，交叉项抵消，且 $u_\alpha u_\eta=1$。得到逐面元等式
$$
 \sum_i e_i[X_i,Y_i]=8\!\sum_{(\alpha,\eta)=(0,d),(q,n)}
  \big([K_\alpha,K_\eta]-[M_\alpha,K_\eta]-[K_\alpha,M_\eta]\big). \tag{3}
$$
对离磁端距离 $\asymp l$ 的内盘或二倍外壳，普通或截断字符腿均至多 $C a_l/l^{|\alpha|}$，$a_l=\chi_l/l^3$，$|d|=2$。[四色比较 (4)](plaquette-current-support.md) 所以 (3) 逐端点、逐面元由 $Ca_l^2/l^2$ 上盖。每壳 $O(l^2)$ 枚面元，源权和 $O(R/a_R)$，滑动红外给 $a_l\le C\delta_R/l$。从 $l\asymp R$ 起对二倍壳求和，即证 (1)。

## 在正留数分支收回系数

用 $a^{(0)}_R,b^{(1)}_R,c^{(2)}_R$ 分别表示四色截断对普通磁腿在标量、一次偶极、混合二次导数上的幅度比。可按[方格四极矩 (1)、(4)](plaquette-magnetic-quadrupole.md)取格上参考读数，两个单奇方向由立方对称性共用 $b^{(1)}_R$。在 $L_c>0$ 时，固定宏观环内的每条 $M_\alpha$ 可用相应幅度乘 $K_\alpha$ 替换；误差为 $o(R^{-1-|\alpha|})$。在 (3) 中，各项总共两阶格差，故每对磁端、每个面元的乘积误差在固定切盘内绝对累加为 $o(1)$。切盘外延用上段壳界，一致尾为 $O(B^{-2})$（切盘半径 $BR$）。整条切线上分部求和给 $4\gamma\sum\omega[K_0,K_d]=W_1/2=-4\gamma\sum\omega[K_q,K_n]$，$W_1$ 为原 Wick 交叉配对。因此
$$
 E_R=\frac{2b^{(1)}_R-a^{(0)}_R-c^{(2)}_R}{2\pi G_d}\,W_1+o(1).       \tag{4}
$$
三个幅度独立于两磁窗。这里无需预设它们的差有全尺度极限。在原非零接触记录上，还可在 $N_{24}$ 中用固定真空常数 $d_*G(y,z)$ 代替 $\pi A_6$，总绝对费用为 $O(\epsilon(cR)\delta_R^2)$。确实由 (2)、(3) 及[六源配分误差 (10)](wrong-diagonal-turn.md)，$|\mathbb E J|\le C a_l^2/(l a_R)$，与原来的 $|\mathbb E L|$ 同阶。故同文的配分误差壳和直接适用。

## 何处发生大幅度的精确抵消

该替换在 $2+4$ 型内部仍需保留角标记的符号。取[固定森林 $T_2^+,T_2^-$，式 (2)](six-source-boundary-partition.md)。在规定的内盒中，$T_2^+$ 把 $BC$ 单独相连，把 $A,D$ 各接到外面的 $u_-,u_+$；$T_2^-$ 为其切向镜像。现在要求盒外的 $u_-,u_+,y,z$ **全在同一分量**。两份原六源事件分别给 $J=-2,+2$（两者 $L=0$）。外图 $H'$ 及其四个源对两份事件完全相同，所以它们在每个面元、每对端点恰好相消。按六源矩计的每一份绝对质量为
$$
 2b_2 (Z_{H'}/Z_H)^2\big[-\kappa_{4,H'}(u_-,u_+,y,z)/2\big],
 \qquad b_2=(\sinh\beta_c\cosh\beta_c)^{13}.
$$
这里四源加真空的全通未归一化权正是负四点累积量的一半。它又等于 $G_{H'}(u_-,y)G_{H'}(u_+,z)$ 乘这两份配对流的并合概率。$H'$ 中有一条连接 $u_-,u_+$ 的固定有限路。条件于两流各边奇偶，令整条路每边都开，概率至少为 $(1-\cosh^{-2}\!\beta_c)^{|\mathrm{路}|}>0$。穿孔磁腿与原二点的固定常数比较见上引森林证明。故在原中央宏观切块的非零接触记录上，两份质量各为 $\Theta(\chi_R)$：窗内普通腿各为 $\asymp a_R$，另有 $\asymp R^2$ 个面元和 $\asymp R/a_R$ 的磁权。这对大项可以逐面元完整删除。

原 Ward 匹配现要求弱分支上 $rN_{24}=\mathcal C_R+o(1)$，正分支上则须支付 $\mathcal C_R-rE_R$，其中 $E_R$ 由 (4) 计算。余下两种可能的二源块是角与磁端、或不带磁端的面对角。它们的带符号总权仍待估计。
