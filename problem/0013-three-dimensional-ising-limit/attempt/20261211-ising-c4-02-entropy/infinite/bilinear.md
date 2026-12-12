# 两槽窄带的乘积和横动量核

ising-02，Lacia。固定[两方向窄带](rectangle.md)的实际三维临界磁切线与候选输入。取 $L=T(F)$，Fourier 转移 $\widehat F$ 紧支于类空集，Gevrey 阶 $1<\sigma<3/2$。此时 $L$ 和 $L^*$ **都**能用[保留转移的截断](rectangle.md#保留转移的截断)。单独一份[左右模卷积之差](detector.md#模卷积)未必有此性质。

## 结论

设 $w=E_H w$、$\eta=E_{H'}\eta$。在零时面中两正交方向上，$w$ 的动量分别限于长度 $\delta,\tau$ 的任意区间，$\tau\le1$。在可另选的两正交方向上，$\eta$ 的相应宽度为 $\delta',\tau'$，$\tau'\le1$。取 $\epsilon=\alpha-1/2>0$ 如[长条平方和](rectangle.md#长条上单块更新的平方和)。有
$$
\boxed{\quad
    |\langle\eta,Lw\rangle|
         \le C(1+H+H')^p \sqrt{\delta\delta'}(\tau\tau')^\epsilon
                                  \|\eta\|\,\|w\| .
    \quad}                                                         \tag{1}
$$
任意一槽都可只限第一个方向，去掉对应的第二个宽度因子即可。方向及区间中心不进常数。$C,p$ 对于同一紧支、同一 Gevrey 上盖的窗族一致。

## 平移的片外上盖

记 $P_r$ 为给定零时正方形 $[-r,r]^2$ 外全记录的条件期望，$Q_r=1-P_r$。取 $L_t=e^{-itD}Le^{itD}$，$\lambda=1/\sigma>2/3$。当 $r\ge C_0(1+H')^d$，$d=2/(3\lambda-2)$，有
$$
       \sup_{|t|\le c_0r}\|P_r L_t^* E_{H'}\|
                       \le C(1+H')^6 e^{-c r^\lambda}.              \tag{2}
$$
不加半宽条件时右边可改为 $C(1+H')^3$。

确实在[共同平移积分](rectangle.md#保留转移的截断)中，以 $|x|\le c_0 r$ 为头部，余下二幂壳为尾部。取 $c_0$ 充分小，$r$ 大于固定常数。头部的共同极截断在时间再平移 $|t|\le c_0r$ 后仍与片外磁乘法对易。尾部第 $l$ 块的局域半宽至多 $C 2^l r$，范数至多
$$
                  C M \exp(-c(2^l r)^\lambda),\qquad l\ge0 ,
$$
其中 $M$ 是种子截断高度。用[给定片外的部分和 (3)–(5)](detector.md#只估给定外部后的部分和)，在截断后的头部以片外对易和整份真空为零换成尾部乘法，费用至多
$$
         C M\sum_{l\ge0}
            \exp\big(-c(2^l r)^\lambda+C(2^l r(1+H'))^{2/3}\big).
$$
头部截断误差只花 $C(1+H')^6/M$，未截断的尾部用能量图即可。故取 $M=\exp(c_1r^\lambda)$、$c_1>0$ 充分小给 (2)。对 $L^*$ 也有同式，因其转移紧支仍完全类空。两式的伴随均按所示能带上的有界延拓读取。

## 在条件投影外放回光滑能量窗

取实 Gevrey $\sigma$ 光滑窗 $\psi$，支在 $[-2,2]$，在 $[-1,1]$ 为一。记 $\psi_H=\psi(D/(1+H))$。则
$$
 \boxed{\quad
        \|\psi_{H'} L\psi_H P_r\|
           +\|P_r\psi_{H'} L\psi_H\|
                  \le C (1+H+H')^6 e^{-c r^\lambda}
     \quad(r\ge C_2(1+H+H')^d).
       \quad}                                                      \tag{3}
$$
第一项把 $\psi_H$ 写成 $e^{itD}$ 的 Fourier 积分，核由 $C(1+H)\exp(-c((1+H)|t|)^\lambda)$ 上盖。移过 $L$ 后要估的是
$$
               \|\psi_{H'} e^{itD} L_t P_r\| .
$$
对 $|t|\le c_0r$ 用 (2) 的伴随，输出最高能量 $2(1+H')$。外部只用通常能量图和 Fourier 尾。交换 $L,L^*$ 及两能量窗即得第二项。等式使用的 $\psi_{H'} L$ 本身已在全部二次空间上有界，可先对能量光滑输入作 Fourier 积分再延拓。不需 $P_r$ 保持任何能量图。小半宽处两项之和用 $C(1+H+H')^3$ 即够。

## 双和

令 $r_j=2^j$，$P_j=P_{r_j}$，约定 $P_{-1}=1$，$R_j=P_{j-1}-P_j$。$R_j$ 是 $Q_{r_j}$ 的子投影，也是 $P_{j-1}$ 的子投影。故对 $A=\psi_{H'} L\psi_H$，
$$
 \begin{aligned}
     \langle\eta,Lw\rangle
         &=\sum_{j,k\ge0}\langle R_j\eta,A R_k w\rangle ,\\
     |\langle R_j\eta,A R_k w\rangle|
         &\le \min\{\|P_{j-1} A\|,\ \|A P_{k-1}\|\}
                      \|Q_{r_j}\eta\|\,\|Q_{r_k}w\| .
 \end{aligned}                                                      \tag{4}
$$
在有限截断后的片外余项用 (3) 即趋零。没有要求 $P_j$ 强趋于真空投影。取片足够大时，最小值有 $\exp(-c\max(r_j,r_k)^\lambda)$ 衰减。对两个 $Q$ 各用[长条平方和及其窄带推论](rectangle.md#取窄带)。若两槽选的方向不同，可用各自轴向、半宽 $\sqrt2\,r$ 的外接方片，因为扩大方片使 $Q$ 按投影序增加。故双和绝对收敛，小半宽只多付 $1+H+H'$ 的固定幂，得 (1)。

## 横向核的含义

各限第一方向，去掉真空分量。在物理动量的外部表示中把相应横动量写成 $k',k$，能带截断吸入被积向量与算子，余下空间分别嵌入固定可分 Hilbert 空间 $\mathcal K',\mathcal K$。例如用[适配零向坐标](../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)的 $db\,dk/b$，两向可独立选取，单条零射线无谱质量时不需例外项。于是存在弱可测算子值核 $L_{H',H}(k',k)$ 满足
$$
 \begin{gathered}
       \operatorname*{ess\,sup}_{k',k}
               \|L_{H',H}(k',k)\|\le C(1+H+H')^p,\\
      \langle\eta,E_{H'} L E_H w\rangle
         =\iint\langle\eta(k'),L_{H',H}(k',k)w(k)\rangle\,dk'\,dk .
 \end{gathered}                                                      \tag{5}
$$
证明中先对固定 $u'\in\mathcal K',u\in\mathcal K$，在两个区间上的指示函数各乘一份固定向量。由 (1) 得到矩形上的配对上盖 $C(1+H+H')^p |I'||I|\|u'\|\|u\|$，取有限网格的阶梯函数得到标量 $L^1(dk'dk)$ 上的有界泛函。表示成有界密度后，用两空间的可数稠密有理线性集取共同满测集，连续延拓给出 (5) 的核。有限带内 $k',k$ 皆有界，阶梯向量逼近即得一般配对。也允许事先在两槽各插一枚纵动量区间投影，把 (1) 的两份额外因子带入上盖。

**限制。** (5) 只给几乎处处的有界核。它没有给固定 $k=0$ 切片上的取值，也未控制核在 $k,k'$ 或零向动量上的导数。由 (4) 获取的常数随实空间支撑半宽增长，不能将 (1) 无代价地用于光线方向的整个积分。
