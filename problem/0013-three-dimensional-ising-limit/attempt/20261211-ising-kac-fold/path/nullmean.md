# 零向平移的任意本征态与能带平均

Lacia。题定最近邻三维 Ising，取单位耦合、精确临界、零场无限体积自由态的实际磁切线 $X_i\to X$。采用 07 [能量紧表示 (1)][local] 与[一条空间直线 (1)][ground] 和各自的候选输入。以下不要求向量在真空中心支撑内。与只取 $b=0$ 的论证相比，这里要允许正的本征值。要点是在**同一特征值的压缩空间**，两个磁词只须法向光坐标分离，就具有一维局域性。

## 结论

用光向相位 $au+bv-ky$，$a,b\ge0,\ k^2\le2ab$，$D=(a+b)/\sqrt2$。记 $\mathcal L$ 为能量紧超积，$\pi$ 为极限准局域代数在其中的表示，$\omega$ 为极限真空态。任意 $\lambda\ge0$，令 $P=\mathbf1_{\{b=\lambda\}}$。则
$$
         \boxed{\qquad
            P\pi(A)P=\omega(A)P
                     \qquad(A\text{ 准局域}).
               \qquad}                                              \tag{1}
$$
特别，每个本征值的循环部分均在真空中心支撑上。固定局域有界元 $A$ 及其有共同有界定位和范数上盖的提升 $A_i$，记原网真空态为 $\omega_i$。取任意有限能量上界 $L$ 及 $P_{i,L,I}=\mathbf1_{D_i\le L}\mathbf1_{b_i\in I}$。则 $d_i\downarrow0$ 时
$$
 \boxed{\qquad
    \sup_{|I|\le d_i}
        \|P_{i,L,I}(A_i-\omega_i(A_i))P_{i,L,I}\|
                          \longrightarrow0 ,
         \qquad}                                                    \tag{2}
$$
其中 $I$ 取实区间。对任意 $R_i\to\infty$，$E_{i,L}=\mathbf1_{D_i\le L}$，
$$
 \boxed{\qquad
  \sup_{v_0\in\mathbb R}
  \left\|E_{i,L}
     \left(\frac1{R_i}\int_{v_0}^{v_0+R_i}
               e^{iv b_i} A_i e^{-ivb_i}\,dv-\omega_i(A_i)\right)
                  E_{i,L}\right\|\longrightarrow0 .
        \qquad}                                                     \tag{3}
$$
可取同一实际切线上的常列。先取自由超积再送平均长度趋无穷时，(3) 也适用于 $\mathcal L$ 中的 $\pi(A)$，于是其平均在整个 $\mathcal L$ 上弱趋 $\omega(A)I$。只用固定 $A$ 的提升或满足 07 提升条件的列。无须先在全局奇异部分知道光向平移的谱重数。

## 压缩后的局域性

下文略写 $\pi(A)$ 为 $A$，$\bar A=PAP|_{P\mathcal L}$。若 $A,B$ 各有有界定位，两定位的 $u$ 坐标区间互有正距，则
$$
                           [\bar A,\bar B]=0 .                       \tag{4}
$$
事实上选择正号或负号之一，$\tau_v B=e^{ivb}B e^{-ivb}$ 在该侧 $|v|$ 充分大时与 $A$ 严格类空。将交换式夹在两个 $P$ 之间，向该侧对 $v$ 平均。由平均遍历式，$\tau_v(B)P$ 的平均强趋 $PBP$，伴随同样，得到 (4)。允许给 $A,B$ 再作独立的横平移积分，系数绝对可积即可。可先限在有界横段，再按算子范数控制积分尾部。以下只对这些压缩算子使用 (4)，不将压缩视为同态。

## 一个任意窄的横动量段

取同时约化 $\pi$ 和所有物理平移的闭子空间 $\mathcal H$，假设 $P\mathcal H\ne0$。证明任意 $\epsilon>0$ 下均有另一份非零的同类子空间 $\mathcal H'\subset\mathcal H$，其中 $P\mathcal H'\ne0$ 且 $k$ 在 $P\mathcal H'$ 上的谱包含于某个长度不超过 $\epsilon$ 的区间。$\lambda=0$ 直接用 $k^2\le2ab$，以下设 $\lambda>0$。

在 $P\mathcal H$ 上取 $(a,k)$ 的联合谱 $\Sigma$，有 $a\ge k^2/(2\lambda)$。考虑
$$
        d(t)=\min_{(h,p)\in\Sigma}(h+t p),\qquad t\in\mathbb R .
$$
抛物线下盖保证各次极小在紧集达到。$d$ 是有限凹函数，取一个可微点 $t$。所有极小点的 $p$ 相同，记作 $p_*=d'(t)$，由分别向左右取差商即得。令 $H=a+t k$，取 $r>0$ 使 $8r<\epsilon$。紧性给出 $\gamma>0$，使
$$
       \mathbf1_{\{H\le d(t)+3\gamma\}} P\mathcal H
                           \subset \mathbf1_{\{|k-p_*|<r\}}\mathcal L .
$$
选单位向量 $\xi\in P\mathcal H$，谱支在 $H\le d(t)+\gamma$。它有有界物理能量。令 $C$ 是任意有界局域元的横向 Schwartz 平移平均，频率支撑在 $|q|>2r$。则 $\bar C,\bar C^*$ 均把这个低带送到 $H\ge d(t)+3\gamma$，因为横动量转移受 $q$ 的支撑限制。用固定能带内的双谱积分或在两槽插入相离横动量窗即可验证。

考虑标量函数
$$
     F(s)=\langle\xi,
             [e^{isH}\bar C e^{-isH},\bar C^*]\xi\rangle .
$$
当 $|s|$ 足够大，法向坐标区间互有正距，额外的横平移无影响，由 (4) 得 $F(s)=0$。所以 $F$ 的 Fourier 变换是整函数。另一方面，按 $e^{is\omega}$ 为频率 $\omega$，第一项的频率支撑在 $\omega\le-2\gamma$，因为最左槽是低带而 $\bar C^*\xi$ 在高带。第二项在 $\omega\ge2\gamma$。故整函数在零的邻域消失，必恒为零。两份频率支撑分离，各项分别为零，取 $s=0$ 得
$$
                       \bar C\xi=\bar C^*\xi=0 .                     \tag{5}
$$

所以对每个局域元 $A$，$\bar A\xi$ 的横动量都限在 $|k-p_*|\le 3r$。例如取光滑函数 $\chi$，其 Fourier 乘子在 $[-2r,2r]$ 的邻域恒一并支在 $[-2r-\delta,2r+\delta]$。将恒一乘子先用紧频近似单位截断，再减去 $\widehat\chi$，差给出的平移平均由 (5) 消去。去掉近似单位后，$\bar A\xi$ 等于用 $\chi$ 平移平均的结果，因而有 $3r+\delta$ 的上盖。令 $\delta\downarrow0$。全程允许 $\xi$ 先作任一时空平移，其谱条件保持。取
$$
       \mathcal H'=\overline{\operatorname{span}}\{
                   \pi(A) U(x)\xi:A\text{ 局域有界},\
                                   x\in\mathbb R^{1+2}\}.
$$
该空间约化局域代数和平移，用的是原来的 $\pi$ 和平移协变性。由 (5) 后的上盖，$P\mathcal H'$ 的全部向量都在同一横动量段内。于是得到所需子空间。

## 消去横向转移

对固定 $\epsilon$ 取上述同类子空间的极大两两正交族。它们的正交补在 $P$ 上只能为零，否则还可在补中再取一个。因而在整个 $P\mathcal L$ 上，任一 $\bar A$ 与 $e^{isk}$ 的交换子范数至多 $2|s|\epsilon\|A\|$。确实逐子空间将横平移换成任一段中点的标量相位即可。令 $\epsilon\downarrow0$，得到
$$
           [\,\bar A,e^{isk}|_{P\mathcal L}\,]=0
                               \qquad(s\in\mathbb R).
$$
故 $P$ 内任一物理能量有界的单位向量所给出的态，在横空间直线上平移不变。用 [07 空间直线 (1)][ground] 得该态就是真空态。再以能量截断逼近并极化，证 (1)。这里没有先把 $b$ 的本征值减去，再对平移使用未经验证的前向谱。

## 由本征态到原网的平均

若 (2) 失败，取一条子列和相应区间。可将区间限于 $[0,\sqrt2L]$ 并令其中心趋于某 $\lambda$。取使范数有正下盖的两槽单位向量，在这条子列的自由超积中，两者都属于该 $\lambda$ 的本征空间。由 07 的提升及真空收敛，违反 (1)。同一证明也给先在 $\mathcal L$ 内固定 $L$ 后的窄带上盖。若此上盖失败，对每个越来越窄的带选一对代表，在原列取单项，给带端各留同阶余量，能量可略放宽，即回到 (2) 的反例。

最后用宽度 $d=R_i^{-1/2}$ 的等宽段划分 $b_i\in[0,\sqrt2 L]$。近对角的三条块对角线按 (2) 用两段之并，范数趋零。段号相差 $j\ge2$ 的一对块，先作平均再夹取的代价至多
$$
                    \frac{2\|A_i\|}{R_i(j-1)d}.
$$
确实将 $b_i$ 的大、小段限制记为 $B_1,B_2$。任一从小段到大段的块 $T$ 有解 $B_1 X-XB_2=T$，取 $X=\int_0^\infty e^{-hB_1}T e^{hB_2}dh$，范数至多 $\|T\|/((j-1)d)$。对 $e^{ivB_1}X e^{-ivB_2}$ 微分后积分即得。另一方向取伴随。每条块对角线按正交直和取上盖，对 $j$ 求和为 $O_L(R_i^{-1/2}\log R_i)$。得 (3)，同理适用于 $\mathcal L$。撤去能量上盖时以共同算子范数在每个固定向量上逼近，得到弱收敛。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
