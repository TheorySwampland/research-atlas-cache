# 带自由相位的一枚实预解窗

本端 ising-03，Lacia。2026-12-12 UTC。与 05、02 核对的接口。采用 05 [实预解窗 (1)–(4)](../20261211-ising-c4-05/energy/resolvent.md)、[长度余项 (1)–(4)](../20261211-ising-c4-05/energy/virial.md)，02 [原格回归 (6)–(7)](../20261211-ising-c4-02-entropy/balance/return.md)及本端[内部作用量 (2)](action.md)、[磁质量窗 (1)–(3)](support/window.md)的候选前提。全程使用增广网的长度与整锥模期望。固定题定实际临界切线 $X$，归一 $K_X(1)=1$，$H=M^2$，$J$ 为单磁嵌入。

## 终端条件

预先固定 $q>0$，$f(m)=1/(m^2+q)$，$v=J f$，记 $A_X=\|M v\|^2$。有普通极限
$$
    \boxed{\qquad
    \ell_X[f]=\lim_{t\to\infty}
       \frac{4t^2 A_X-\|\Lambda e^{-itH}v\|^2}{4t}
          \in\mathbb R\cup\{+\infty\}.
    \qquad}                                                        \tag{1}
$$
若对每一条实际切线有 $\ell_X[f]\le0$，则完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 成立。等价的充分条件是对每条切线各有一列 $t\to+\infty$ 使
$$
             \|\Lambda e^{-itH}v\|^2\ge4t^2 A_X-o(t).
$$
这个下盖尚未证明。因 $f$ 为实，(1) 中的分子也可换成 $d_X(e^{-itm^2}f)$，多出的 $\int |f'|^2d\rho_X$ 有限。05 [原点梯度 (5)](../20261211-ising-c4-05/energy/origin.md)在**零相位**的差为 $d_X(f)$，不能把这个固定实数直接除以 $4t$ 来计算 (1)。

## 无紧支截断

质量增长及实预解稿给 $v\in\operatorname{Dom} M\cap\operatorname{Dom}\Lambda$。因此 (1) 的存在及下式直接由作用量稿得到，
$$
 \ell_X[f]=t A_X-\frac{\|\Lambda e^{-itH}v\|^2}{4t}
            +\int_t^\infty
               \|M e^{-i\kappa/(4u)}e^{-iuH}v\|^2 du .
                                                                    \tag{2}
$$
以下只需处理 $\ell_X[f]$ 有限的情形。按该稿，$v\in E\mathscr K$ 且其内部模绝对一阶矩有限。因 $E$ 与质量强交换且 $f>0$，整份单磁列都在 $E$ 中。记 $x=\log m$，$d\lambda_X(x)=w(x)dx$ 为磁质量推前。密度与 $w>0$ 几乎处处由[单窗的标准部分](support/current.md#磁质量的标准部分)给出，这里只需单磁列整个在 $E$ 内。记
$$
        \chi(x)=f(e^x)^2,\quad Z_X(s)=\int\chi(x-s)w(x)dx,\quad
        p_t(x)=\chi(x)w(x+t)/Z_X(t).
$$
在 (1) 无穷时也按 $\lambda_X$ 的原测度定义 $Z_X$，不用 $p_t$。

取 $0\le\eta\le1$ 为实光滑紧窗，在零邻域为一，令 $f_n(m)=f(m)\eta((\log m)/n)$。则
$$
                          \ell_X[f_n]\longrightarrow\ell_X[f].
$$
确实 $D^{\rm int}_+$ 的酉群平移 $\log M$。函数 $e^{i\tau\log M}$ 把该生成元谱移 $\tau$，故在绝对半阶图上范数至多 $1+\sqrt{|\tau|}$。在这份图上近零强连续，先用生成元紧谱向量，再用统一图界即可。按 $\eta$ 的 Fourier 反演和支配收敛，$Jf_n$ 在此图中趋于 $v$，由 (2) 的模期望读法即得。

对 $f_n$ 使用[紧窗下盖 (2)–(3)](support/window.md#正常化的局部下盖)，$Z_n$ 对应 $\chi_n=\chi\eta(\,\cdot\,/n)^2$。设 $L(\xi)=\xi\tanh(\pi\xi/2)$，$j(t)=\cosh t/(\pi\sinh^2 t)$。则
$$
 \boxed{\quad
    \frac{2\ell_X[f]}{Z_X(0)}
       \ \ge\ (L\log Z_X)(0)+
                  \int j(t)\operatorname{Ent}(p_0\mid p_t)\,dt
                      +\frac{\int\chi b_A}{Z_X(0)} .
  \quad}                                                           \tag{3}
$$
$b_A$ 是[局部压力稿 (2)](support/local.md#三种代价)中任意一枚固定实外窗的非负损失。验证极限时，紧段上各 $Z_n$ 连同前两阶导数一致收敛。因 $\chi$ 在负端及其导数有界，正端均为 $O(e^{-4x})$，质量幂上盖足用。故 $L$ 在小 $t$ 的对称二阶差通过极限。在远处，$Z_n(t)\le Z_X(t)$，且 $\log Z_X(t)$ 至多线性增长，故可对 $\log Z_n(0)-\log Z_n(t)$ 加可积下盖的补项后用 Fatou。归一密度 $p_{n,t}$ 在每个 $t$ 对 $p_t$ 有 $L^1$ 收敛，相对熵由非负积分核 $h(a,b)=a\log(a/b)-a+b$ 下半连续。另对末项用 Fatou，证 (3)。

若 $X$ 非固定，(3) 仅保首项时严格。否则全部非负余项均为零。因 $\chi>0$，相对熵取等给对几乎处处 $t$，$\log w(x+t)-\log w(x)$ 几乎处处常数。由局部可积性及分布平移连续性，$\log w$ 为仿射函数。所有外窗余量同时消失后，按[条带等号](support/local.md#条带损失和等号)给整场尺度律。

## 回归与实窗

$Z_X(0)$ 在实际切线紧集上连续严格正，各固定阶导数同样连续。用上述尾上盖即可将紧质量窗连续性传给本窗。且 $|\chi^{(j)}|\le C_{j,q}\chi$，所以所有正阶对数导数都有统一上盖。沿用[预定质量窗末节](support/window.md#对全体切线只需一个窗)，$(L\log Z_X)(0)$ 是有界连续读数的轨道导数。若 (1) 对所有切线非正而 C 失败，导数在回归测度支撑的非固定部分处处严格负，与单侧回归平衡冲突。最后用 07 [排漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)等上游得到题面全部量词。

另在无相位的单个实预解窗上，与 05 对照核实的余量判据见其[允许正缺口 (1)](../20261211-ising-c4-05/energy/allowance.md)。两种判据不可直接替换。该稿的 $D$ 等于 02 [方差 (1)](../20261211-ising-c4-02-entropy/front/variance.md)的 $4Ne$，而此处 (2) 的积分包含所有更晚的相位。
