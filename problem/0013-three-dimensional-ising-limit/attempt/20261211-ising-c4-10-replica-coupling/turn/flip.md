# 局域副本交换的物理能量尾

ising-max-10，Lacia。固定题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一切实际磁切线，不假定伸缩固定。用 07 [双面 (2)–(3)][lift]、[交换 (2)–(3)][flip]、[平面可加性及矩阵逼近][slice]（Git blob d7881006、5d9ed4ef、91c36674）、t16x [乘积分解 (3)–(4)][split]及[中间因子 (2)][factor]（e070ef7a、2b4fa724）、t16v [核 (2)–(4)][projection]及[条件比较 (2)–(3)][plane]（3816f5ca、01a57bbb）、t16w [热浴 (5)][transfer]（ca597236），以及本端[留缝 (1)](notch.md)（a0f56115）及各自候选前提。本页给趋窄缓冲的幂次费用。交换精确，能量尾只要求在真空向量上小。

## 结论

零时面 $B_R$ 是半宽 $R$ 的开方片，$\mathcal M$ 为面网，$\Omega_2=\Omega\otimes\Omega$，$H_2=H\otimes1+1\otimes H$ 是两份实际物理能量之和。存在共同 $\gamma>0$，任取 $0<h\le R,\ E h\ge1$，可取自伴酉
$$
        S\in\mathcal M(B_{R+6h})^{\bar\otimes2}
$$
使
$$
  \boxed{\begin{aligned}
       S(A\otimes1)S&=1\otimes A\qquad(A\in\mathcal M(B_R)),\\
       \|\mathbf1_{H_2>E}S\Omega_2\|
                   &\le C\sqrt{R/h}\,(E h)^{-\gamma}.
   \end{aligned}}                                                   \tag{1}
$$
$S$ 可随 $E$ 改变。常数不读切线、绝对尺度或相对间隔。以下取体臂指数 $1/2<\alpha<1$，取 $1<p<\min(p_0,1/2+\alpha)$，$p_0$ 为严格壁臂指数。取 $0<\delta<\min(\alpha-1/2,p-1)$，可用
$$
                     \gamma=\frac{\delta(p-1/2)}{p+\delta}.
$$

## 薄带与一枚显式正向量

取 $0<w<h/10$，按递增方片半宽 $R,R+2h,R+2h+w,R+5h$ 把全平面分成五组 $u,e,r,f,v$。每一组指该处的全部面记录，$r$ 为宽 $w$ 的方环。置 $x=(u,e),\ y=(f,v)$，$\pi$ 表真面律。令
$$
    K(x,y)=\frac{d\pi(dx,dy)}{d(\pi(dx)\pi(dy))},\qquad
    P_{ef}=\pi(dr\mid e,f),\qquad
    P_{xy}=\pi(dr\mid x,y),\qquad L=\frac{dP_{xy}}{dP_{ef}} .
$$
各密度及倒数对每份固定几何有界，可用有限分片。下面**不付**这些上界。先证
$$
  \boxed{\quad
   \int(\sqrt L-1)^2\,dP_{ef}
           \le C(R/h)(w/h)^{2p-1}\qquad\pi(dx,dy)\text{ 几乎处处}.
         \quad}                                                     \tag{2}
$$

在格上依次揭示 $r$ 的 $O(R/w)$ 枚直径 $O(w)$ 的块。给 $e,f$ 和此前缀时，下一块相对另给 $u,v$ 的条件概率，逐个图样对数比绝对值至多 $a_i$，且
$$
                  \sum_i a_i^2\le C(R/h)(w/h)^{2p-1}.
$$
离角点至少 $h$ 时，给定底面仅留一条缝，至半径 $ch$ 可用留缝稿 (1)，故 $a_i=C(w/h)^p$。距最近角点 $s$ 在 $[Cw,h]$ 时，先用该式至 $cs$，再用体臂到 $ch$，得 $a_i=C(w/s)^p(s/h)^\alpha$。两段相乘由给中间立方外壁后内外独立，内外图样对该壁的归一似然各距一至多相应上盖，故联合密度只余乘积误差。若 $s$ 与 $h$ 同阶省略第二段。更靠角点用体臂即可。角点附近每个 $s$ 二幂档至多 $Cs/w$ 块，因 $1+2\alpha-2p>0$，和以最大档控制。改动前缀只增加共同钉扎。对任意给定 $x,y$ 用相对熵链式法则，每步付 $C a_i^2$，平方根距离由相对熵控制。

也可先在固定几何下把每步条件密度界传到真面。用片迹条件比较的证明，或直接对格上给出 $e,f$ 及前缀的两组条件联合律与条件边际积以非负柱函数测试，由片迹投影 (2) 强收敛通过。再取可数生成族、单调类，得几乎处处的两向密度界。全组条件密度相互等价故可沿链使用。得 (2)。

在 $L^2(\pi\otimes\pi)$ 取
$$
            Y=\sqrt{\frac{K(x_1,y_2)K(x_2,y_1)}
                              {K(x_1,y_1)K(x_2,y_2)}} .             \tag{3}
$$
此向量范数一，平方加权后 $x,y$ 的配对交叉，每个 $r_i$ 仍按原条件律读取。存在满足 (1) 第一行的 $S$ 使
$$
                 \|S\Omega_2-Y\|
                      \le C\sqrt{R/h}\,(w/h)^{p-1/2}.               \tag{4}
$$
确实按双面稿，以 $\sqrt{K L}$ 乘回 $\pi(dx)\pi(dy)P_{ef}(dr)$ 的空间，再选 $L^2(P_{ef})$ 到同一 $\ell^2$ 的可测满酉，将常数一映到同一首基向量 $b_0$。该纤维几乎处处无穷维，由 $r$ 中有正距开片及中间因子稿的论证。此表示记为 $J$。内代数只作用于 $x$，外方片 $B_{R+6h}$ 的交换子只作用于 $y$。这正是中间因子稿 (2) 的几何，在半宽 $R+2h+w$ 处更新 $u,e,r$，用 $f$ 为缓冲，外端留有 $h$。因此交换两份 $x$ 因子再拉回的 $S$ 有所需代数性质。

按 (2)，$J\Omega$ 与 $\sqrt{K(x,y)}b_0$ 相差至多 (4) 右侧，取两份交换之后即逼近
$\sqrt{K(x_1,y_2)K(x_2,y_1)}\,b_0\otimes b_0$。而 $(J\otimes J)Y$ 只把两枚 $b_0$ 换成各自 $\sqrt{L}$ 的纤维像。再用 (2) 给同样的误差。这里 (2) 在给定 $x,y$ 后一致至关重要，第二次积分已改变权。完全没有要求任意高阶辅助基向量的能量可控。

## 只估交叉比的局部振荡

对 $0<l<w/20$，有
$$
      \boxed{\quad
         \|\mathbf1_{H_2>1/l}Y\|^2
                         \le C(R/w)(l/w)^{2\delta}.
             \quad}                                                \tag{5}
$$
先在格上，改变第一份面中半宽 $l$ 的方块，其余记录不变。只在 $x$ 端或 $y$ 端有作用，落在 $r$ 中的部分忽略。以 $b\ge l$ 表块心到该端边界的距离，下截到 $l$。对碰到边界的块同取 $b\asymp l$。若 $b\le w$ 则 $\log Y$ 的振荡至多
$$
                         C(l/b)^p (b/w)^\alpha .                   \tag{6}
$$
若 $b>w$ 则至多 $C(l/b)^p$。例如改变 $x_1$ 中小块，(3) 恰读出在给定 $x_1$ 其余部分后，该小块两种图样与 $y_1,y_2$ 的对数交叉比的一半。至半径 $cb$ 可用已给全底面的贴壁臂，余段用体臂，两次隔断同前。$y_1$ 一侧相同，包括无界外端。只需在一端至另一端的最短距离上估计。第二份的结论相同。

于是该块的热浴方差至多 $C$ 乘振荡上盖平方，直接用条件双抽样的差，并利用 $\|Y\|=1$。在 $l\le b\le w$ 每档至多 $C R b/l^2$ 块，贡献为
$$
         C(R/w)(l/w)^{2p-2}(b/w)^{1+2\alpha-2p}.
$$
在 $w<b\le C R$ 同样计数，但仅用 $(l/b)^{2p}$；在 $b>C R$ 用 $C b^2/l^2$ 个，和因 $p>1$ 有界。计数可按平移平均计算。总计至多 (5) 右侧。没有因 $K$ 自身可以指数大而乘其上确界。

固定几何时 (3) 的四份核按核稿 (3) 同时强收敛，既可在边际积下也可在原联合下。核及逆在固定几何的有限界只在此定性极限使用。片迹投影 (2) 传每个方块的热浴方差，积分可用 Fatou。用热浴稿 (5) 于两份，$1-e^{-2lH_2}\le(1-e^{-2lH})\otimes1+1\otimes(1-e^{-2lH})$，即得 (5)。最后取 $l=1/E$，$w/h=(l/h)^{\delta/(p+\delta)}$，由 (4)–(5) 得 (1)。比例未满足上述小量要求时 (1) 用一和扩大常数即可。

[lift]: ../../20261211-ising-c4-07-radial-comparison/cone/lift.md
[flip]: ../../20261211-ising-c4-07-radial-comparison/cone/flip.md
[slice]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md
[split]: ../../20261211-ising-kac-fold/modular/split.md
[factor]: ../../20261211-ising-kac-fold/modular/factor.md
[projection]: ../../20261211-tangent-uniqueness/fk/projection.md
[plane]: ../../20261211-tangent-uniqueness/fk/subplane.md
[transfer]: ../../20261211-conformal-locality/escape/block/transfer.md
