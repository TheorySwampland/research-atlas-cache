# 原格单站尾、真面维数与应力迹在同一条轨道上的总量公式

## 1　匹配同一段伸缩时间

采用[停时 (1)–(2)](rootclock.md)、[维数公式](rootdimension.md)、[空间平方 (3)](squarefield.md)及相应候选条件。格上 $X_R$ 为原磁场在距离 $R$ 尺度的同一归一化，极限统一认回轴距一磁单位。取任意 $m\to\infty$ 的子列使
$$
       \frac1{m\log 2}\int_0^{m\log 2}\delta_{X_{\exp t}}\,dt
                         \ \Longrightarrow\ \lambda .              \tag{1}
$$
使用磁窗紧化，极限支于实际切线集，改变起点固定时间的误差趋零，故 $\lambda$ 伸缩不变。记其遍历分解为 $\int \theta\,d\rho(\theta)$。在 $\theta$ 上写 $D_\theta(2)$ 为[维数稿 (3)](rootdimension.md)中真面能量的精确维数。记
$$
 \Delta_\lambda=\int(2-D_\theta(2))\,d\rho(\theta),\qquad
 A_\lambda=\int h_X(1,\exp 1)\,d\lambda(X).
$$
$h_X$ 就是空间平方稿 (3) 对应力迹二点的正积分，含该稿的原格常数。特别 $A_\lambda=0$ 当且仅当 $\lambda$ 几乎处处是固定点。$\Delta_\lambda$ 一致正离零。

令 $U_m=E_\nu\log W_{2^m}$，其中 $W_{2^m}$ 仍是原格单根半壁振幅，记号与连续面上归一权不同。沿 (1) 有
$$
 \boxed{\qquad
   \frac{2U_m}{m\log 2}\longrightarrow\Delta_\lambda,\qquad
   \frac{1}{U_m}\int_0^{U_m} e^{2u}\pi(|Z|>e^u)\,du
                   \longrightarrow\frac{A_\lambda}{\Delta_\lambda}.
   \qquad}                                                        \tag{2}
$$
等价地有
$$
     \lim_m \frac1{m\log 2}
       E_\pi\min\{Z^2,2^{m\Delta_\lambda}\}=A_\lambda.             \tag{3}
$$
这个公式把一个在无限面上的固定随机变量的尾，与三维原格沿同样对数长度所访问的全部理论相联系。在[简单周期分支](periodpower.md)，$\lambda$ 唯一，右侧用一周期平均，(2) 的尾平均就有普通全极限且严格正。一般情形不把稀疏游移忽略，另有[总尾 (1)–(2)](roottail.md)的逐阈值判据。

## 2　增长率中的维数因子

写
$$
  C_m=2^{3m/2}\Gamma_\eta(\sigma_o,X^{\rm ax}_{2^m}),
     \qquad X^{\rm ax}_R=\sigma_{(0,0,R)}/g_R,\qquad
  P_m(q)=\frac{\log E_\pi C_m^q}{m\log 2}.
$$
先证沿 (1)
$$
         P_m(q)\longrightarrow \tfrac32 q+\int p_\theta(q)\,d\rho(\theta).
                                                                    \tag{4}
$$
$p_\theta$ 是维数稿的 (1)。为避免假设二幂时间一步遍历，令 $l$ 取充分大固定实数，按对数长度 $l$ 把格子上从一到 $2^m$ 的轴分段，对起始偏移在 $[0,l]$ 内平均。两相邻段的 $q$ 次矩可在固定常数以内相乘，由[面测度稿 (4) 的证明](rootmeasure.md)在原格作。根及两个不足长的段费用为 $O_q(1+l)$。每一整段的两格轴端均可换成同高度单位下的清洁窗，代价为每段 $O_q(1)$ 的对数。故若 $B_t(l,q)$ 为格上两端半径 $\exp(t-l),\exp t$ 的这份对数矩，$L=m\log2$，则
$$
  P_m(q)=\tfrac32 q+\frac1{Ll}\int_l^L B_t(l,q)\,dt
                     +O_q(1/l+l/L).
$$
实半径的取整用固定倍率比较即可。沿任意使 $X_{\exp t}\to X$ 的列，固定 $l$ 后的 $B_t$ 收敛到[维数稿第 2 节](rootdimension.md)的 $F_X(l,q)$。这是[穿孔标记第 2 节][mark]对固定尺度实际窗的片迹强收敛，正负矩均可用两侧固定幂界通过。特别所用极限函数在实际切线集连续，由每个点的实现列取对角线即可。空间平方稿的 $d_{\exp(t+1)}-d_{\exp t}$ 同理有连续的极限 $h_X(1,\exp1)$。故两者可直接用于 (1)，等价地将相应读数同时加入紧化，极限支于函数图像。

先送 $m$，再送 $l$，用遍历分解和一致线性上盖即得 (4)。右侧可微且导数可过积分，因为维数稿的斜率界一致。由凸性在二处的导数也收敛。$P_m'(2)$ 是按 $C_m^2$ 重权后的 $\log C_m$ 均值除以 $L$，和 $U_m/L$ 的差由[内圈 (7)](rootspread.md)至多 $O(m^{-1/2})$。用 $p_\theta(2)=-3$ 及
$$
         2-D_\theta(2)=3+2p_\theta'(2)
$$
即得 (2) 第一式。这里的 $3$ 来自半壁二次响应的三次幂标定，不能将穿孔时的普通面律替代平方重权。

## 3　真正用到运动方向的部分

置 $d_R=E Z_{\lfloor R\rfloor}^2$，这里按高度截到 $R$。由空间平方稿及上节的连续极限，
$$
 \frac1L\int_0^L(d_{\exp(t+1)}-d_{\exp t})\,dt\longrightarrow A_\lambda.
$$
$d_R$ 固定倍率内的增量一致有界，由[单站 (12)](solverange.md)对截口两侧档求和即得。故望远镜后 $D(m)/L\to A_\lambda$，$D(m)=d_{2^m-1}$。以 $u=U_m$ 用[停时 (2)](rootclock.md)，得
$$
 E_\pi\min(Z^2,e^{2U_m})/L\longrightarrow A_\lambda .
$$
左侧未除以 $L$ 的截断矩恰为 $2\int_{-\infty}^{U_m}T(u)\,du$。$T$ 有界且负半轴可积，证得其余各式。若只有一份周期上的不变概率，任意发散的对数振幅都可用某个 $U_m$ 在有界距离内逼近，因为它相邻差有界且趋于无穷。这里指序列 $U_m$ 趋于无穷，不要求其差趋于无穷。

从原格单站一次、二次振幅的尺度律本身，只能读出 (4) 在 $q=1,2$ 的值，无法据此置 $A_\lambda=0$。真正带有方向的信息是按 $D(m)$ 计的单位尺度极限增量为应力迹的正积分，以及过线前的有号和在终值中没有抵消掉这份增长。要消去它，仍需控制大振幅环境中的有号剪切。

[mark]: ../../20261211-ising-c4-03-even-channel/mark.md
