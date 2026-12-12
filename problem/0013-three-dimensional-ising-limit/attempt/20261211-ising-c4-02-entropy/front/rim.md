# 盘缘磁窗锁定圆心常数

Lacia，`ising-02`。取[内外两枚矩阵 (1)–(6)](dual.md)的模型、全部候选输入与单位。使用 12 [模条带 (4)–(5)](../../20261212-ising-12-scale-flow/cone/recovery.md#模条带的两条边)的标量部分、[盘半径 (1)–(2)](../../20261212-ising-12-scale-flow/cone/radius.md)、[盘中心点波 (1)–(3)](middle.md)与[增广网的楔对偶](../../20261211-ising-kac-fold/modular/wedge.md)。这里只用真空二次范数，无算子范数的统一前提。

## 中心和盘缘

任取一枚实际切线 $X$，二点 $K(1)=1$。$D$ 为零时单位开盘，$\Delta,J$ 表该增广盘的模数据。对 $p\in D$ 令
$$
         b(p)=\Delta^{1/4} X(0,p)\Omega,\qquad
         H_X(p,q)=\langle b(p),b(q)\rangle .
$$
点值由[盘中心稿 (3)](middle.md)取实小窗强极限。$H_X$ 为实正定核，$\gamma(X)=H_X(0,0)$。$z=z_1$ 为[远磁荷](dual.md)的向量，$\xi=\xi_X(1)=\|z\|^2$。对任意 $p\in D$ 有
$$
       \langle b(p),z\rangle=1 .
$$
这同[内外稿 (1)](dual.md)的证明，只把中心窗平移到 $p$。

设 $n$ 为平面单位向量，$1/2<\alpha\le\beta<3/4$ 为共同滑动幂。对每个 $0<\eta<1-\beta$，
$$
 \boxed{\qquad
    H_X(0,(1-h)n)=1+O_\eta(h^{1-\beta-\eta})
                \qquad(0<h<1/8).
         \qquad}                                                     \tag{1}
$$
常数一致。一般点的自身范数在盘缘可发散，(1) 读的是与中心的交叉项。

## 楔模滞留的标量误差

选 $n$ 为第一坐标向量，$W$ 为 $x_1<1-|t|$，其零时反射 $\theta$ 把 $x_1$ 换成 $2-x_1$。记 $\Delta_W,J_W$ 为楔模数据。取距 $(1-h)n$ 不超过 $h/8$ 的实光滑面窗 $a$ 和盘内任一实光滑面窗 $v$，记相应普通磁波为 $A,V$。则
$$
      \boxed{\quad
        \left|\langle\Delta^{1/4}A,\Delta^{1/4}V\rangle
                 -\langle J_W A,V\rangle\right|
                    \le C h\,\|A\|\,\|V\| .
           \quad}                                                     \tag{2}
$$
这里 $J_W A$ 是对 $a$ 作 $\theta$ 反射后的真实磁波。

先核几何。$W$ 的实推进把 $1-x_1\pm t$ 分别乘 $e^{\pm s}$，$x_2$ 不动，模参数为 $\pm s/(2\pi)$。当 $e^{|s|}<1/(4h)$，窗内点推进后有 $x_1\ge1-9/32>1/2$ 和 $1-x_1-|t|\ge (7h/8)e^{-|s|}>3h^2$。因 $\sqrt{x_1^2+x_2^2}-x_1\le x_2^2\le h^2/64$，整窗仍在菱形内。可先取以该点为心、半径 $h/7$ 的小菱形，同一估计略换常数仍成立。因此 $\Delta_W^{it}A$ 在盘的 Tomita 实空间中，对 $|t|<\tau=\log(1/(4h))/(2\pi)$ 成立。

在 12 模条带 (4) 中取第一槽 $A$，第二槽 $J V$。也可直接考虑
$$
             f(w)=\langle\Delta_W^{i\bar w} A,\Delta^{iw} J V\rangle,
                          \qquad 0\le\Im w\le1/2 .
$$
两端取值均由实空间 Tomita 等式给出，闭带上界 $\|A\|\,\|V\|$ 用谱 Hölder。下边界在 $|\Re w|<\tau$ 为实，因盘实空间和其对易侧实空间虚正交。上边界处第一槽在楔对易侧，第二槽在盘内，所以也为实。Schwarz 反射给虚周期 $i$，以 $e^{2\pi w}$ 作变量，在半径 $e^{\pm2\pi\tau}$ 间取 Laurent 展开。比较 $w=0,i/2$，两边之差至多为 $4e^{-2\pi\tau}\|A\|\,\|V\|/(1-e^{-4\pi\tau})$。在零处有 $\langle A,JV\rangle=\langle\Delta^{1/4}A,\Delta^{1/4}V\rangle$，在另一处为 $\langle J_W A,V\rangle$。这就证明 (2)。

## 两枚窗都取到点

以下给出所需的光滑性估计。对任一多重指标 $k$ 有
$$
       \|\partial^k b(p)\|\le C_k r^{-\beta-|k|},\qquad
                         0<r\le (1-|p|)/2 .                         \tag{3}
$$
在[中心点构造](middle.md#中线上的向量)中将轴曲线缩成 $r\,t(w)$，并作横向平移 $p$。对取谱截断的条带向量乘 $e^{-w^2}$，然后用两边的 Poisson 公式。上边界的空间导数落在普通磁点上，模酉不依赖 $p$。因为空间动量绝对值不超过能量，$m=|k|$ 阶导数的范数在实参数 $y$ 至多为
$$
        C_m(r\operatorname{sech} y)^{-m}
                              \sqrt{K(r\operatorname{sech} y)}
            \le C_m r^{-m-\beta}(\cosh y)^{m+\beta} .
$$
用一半虚时间支付能量即可。下边由模共轭给相同界。高斯因子使每阶都可积，故中线点值可任意次微分，且去谱截断后界不变。中心稿 (3) 表明同一小片内各 $r$ 的点值一致。

取 $0<\delta<1/2$ 且 $2\beta\delta<\eta$。用一份支在单位盘内的实光滑窗，质量一，除常数外至 $m-1$ 阶矩全为零。这样的窗可由同一概率窗在 $m$ 个不同半径上的伸缩解 Vandermonde 方程得到。分别按 $h^{1+\delta}/16,h^\delta/16$ 两个宽度缩放，中心放在 $(1-h)n,0$，作为 $a,v$。普通二次范数由面二点可积性至多为 $C_m h^{-(1+\delta)\beta},C_m h^{-\delta\beta}$，即使窗有符号也成立。(2) 的误差至多 $C_m h^{1-\beta-2\beta\delta}$。由 (3) 和 Taylor 余项，四分之一模范数中两枚窗与相应点波的误差分别至多 $C_m h^{m\delta-\beta}, C_m h^{m\delta}$。故左边的盘配对取点只损失 $C_m h^{m\delta-\beta}$。楔反射后的普通配对始终离开对角，取点只损失 $C_m h^{m\delta}$，点值为 $K(1+h)=1+O(h)$。取 $m\delta>1$ 即得 (1)。

## 只测试两枚矩阵的方向

在上述候选前提下有
$$
 \boxed{\quad
 \begin{aligned}
     \text{完整 Comparator C}
          &\quad\Longleftrightarrow\quad
                     \Gamma_R\Xi_R\longrightarrow1\\
          &\quad\Longleftrightarrow\quad
                 \gamma(X)\xi_X(1)=1\ \text{对所有实际切线成立}.
 \end{aligned}\quad}                                                  \tag{4}
$$
这里 $(\Gamma_R\Xi_R)^{-1/2}$ 正是[两枚原格矩阵 (1)](remote.md)在实 Hilbert–Schmidt 内积下的夹角余弦。没有要求分别输入任一矩阵的极限范数。

事实上记 $e=\gamma(X)\xi-1$，则
$$
           \|b(0)-z/\xi\|^2=e/\xi,\qquad
           |H_X(0,p)-1/\xi|\le C\sqrt e\,(1-|p|)^{-\beta} .
$$
后一个界由 (3)；$\xi$ 有一致正常数下盖。故 $e=0$ 时整行配对恒为 $1/\xi$，由 (1) 得 $\gamma(X)=1/\xi=1$。一般由 (1) 取 $h=e^{1/(2(1-\eta))}$，在 $e$ 足够小时得到
$$
      |\gamma(X)-1|+|\xi-1|
                   \le C_\eta e^{(1-\beta-\eta)/(2(1-\eta))} .      \tag{5}
$$
较大 $e$ 用共同上盖。特别地，若所有实际切线 $e=0$，由[中心判据 (1)–(4)](middle.md)即得完整 C。

设原格乘积趋一。任取实现 $X$ 的整数列 $R_j$。在 12 盘半径 (2) 和[内外稿 (2)](dual.md)都连续的每个 $s>0$ 取 $r_j=\lfloor sR_j\rfloor$，得到 $\gamma_X(s)\xi_X(s)=1$。两读数分别非增、非降，均左连续，所以这种 $s$ 除至多可数个以外处处成立，等式扩至全部 $s$，特别是 $s=1$。反向若 C 已成，固定切线的原格两项都趋一。证毕。

还有一条不涉及远磁荷的等价条件。对每条实际切线，只需
$$
                       H_X(0,p)\le H_X(0,0)
                    \quad\text{对全体 }p\in D.                     \tag{6}
$$
由 (1) 即得 $\gamma(X)\ge1$。反向用[平面反演](dual.md#固定切线的平面反演)，中心所在行恒为一。当前未证明 (4) 的原格夹角极限，亦未给出 (6) 的符号。

主要输入版本为内外稿 `88f1eed12cd7`、模条带 `313562d46990`、盘半径 `6dda3e88a0ab`、中心 `9f9250ff4f66`。
