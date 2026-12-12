# 周期正源的逐点二次上盖

ising-04，Lacia。以下使用[单层静态压强 (1)–(4)](../band/scalar.md)、[正轴全纯性](../band/periodic.md)、[常场单位 (1)–(2)](../band/native.md)和这些稿件所列候选输入。场 $Y$ 为任一实际三维临界磁切线，可取任意固定正单位。记 $\Lambda_Y(w)=\log E e^{Y(w)}$。

## 周期体积

$a(y)$ 是一份固定格子 $\mathcal L\subset\mathbb R^3$ 的连续周期函数，$0<a_0\le a\le a_1<\infty$，胞平均用 $\langle\cdot\rangle_{\mathcal L}$。取边长同时趋无穷的长方体 $V$，置
$$
      P_a(s)=\lim_V |V|^{-1}\Lambda_Y(s a\mathbf1_V),\qquad s>0 .
$$
极限与所取长方体无关。对数配分对物理域超可加，且在格子平移下不变。先用一个固定的整周期大平行六面体平移铺砌，取体积平均的下盖。反向对一个固定长方体，沿其三边方向把略加大三个边长所得向量各自舍入至最近格子点。把加大长度取成格子覆盖半径的充分大固定倍，则这三个向量生成的平行六面体在适当平移后能包含长方体，体积比在最短边趋无穷时趋一。确实将矩阵按行除以对应边长后，误差第 $i$ 行是 $O(1/l_i)$，逆矩阵的同行误差也为这个量，被预留长度吸收。用这些格子平移的不交长方体铺入任意大的整周期平行六面体，得所需上盖。余域用零下盖。由正场单调比较，
$$
           F_Y(a_0s)\le P_a(s)\le F_Y(a_1s).
$$

记 $m_s(y)$ 为场在全空间正磁源 $s a$ 下的均值密度。按 GKS 从有限正源盒递增取得，受 $F'_Y(a_1s)$ 控制，且不小于 $F'_Y(a_0s)>0$。它有连续周期代表。确实若两份平移后的场源相差至多相对量 $\delta$，由单调性和 GHS 的径向凹性，对应均值也彼此不超过 $1+\delta$ 倍。先在有限支撑作比较，再耗尽，得平移的 $L^\infty$ 连续性。盒内的均值 $m_{s,V}$ 与 $m_s$ 的差按体积平均趋零。可用固定倍数周期胞的邻域从下夹住内区，再扩大这个邻域。因此
$$
      P'_a(s)=N(s):=\langle a m_s\rangle_{\mathcal L},\qquad
              s\longmapsto N(s)/s\ \text{严格递减}.                \tag{1}
$$
求导可先用 GHS 凹性和正紧区间上一致上盖。严格性按下段的解析性，$N$ 凹，$N(0)=0$，若比例在两点相同即有一段线性，与 $P_a(s)/s^2\to\infty$ 于零点及趋零于无穷远矛盾。还有 $N'(s)<N(s)/s$，由凹性和非线性。

$P_a$ 在 $s>0$ 上实解析，且对任意有限枚有界实周期扰动保持在正源内时局部联合实解析。证明在正实基点取小复邻域，所有实际出现的场在 $V$ 内实部有共同正下盖。用 Lee–Yang 及固定盒场传递取得对数的全纯分支，零源区域可先加趋零正场或用 Hurwitz。每体积实部由绝对值窗和单层压强上盖一致控制，基点值有界，缩小复邻域后为正规族。实开集上的极限唯一。扰动需要在同一周期格子下取值。

## 任意实扰动的上盖

令 $f=s a$，$N=N(s)$。对任意实平方可积 $w$ 支在 $V$ 内，有
$$
 \boxed{\quad
      \Lambda_Y(w)
        \le (P_a(s)-s N/2+o_V(1))|V|
              +\frac12\int_V \frac{m_s(y)}{s a(y)} w(y)^2\,dy .
       \quad}                                                      \tag{2}
$$
误差与 $w$ 无关。证明先在有限零场铁磁图。对严格正实表 $f$，有
$$
       \nabla^2\Lambda(f)\preceq
                         \operatorname{diag}\{m_f(i)/f_i\}.
$$
确实 $\Gamma_f f\le m_f$ 逐点由 GHS，$\Gamma_f$ 逐项非负，用
$2z_i z_j\le z_i^2 f_j/f_i+z_j^2 f_i/f_j$ 对称求和即可。这说明 $(u_i)\mapsto\Lambda((\sqrt{u_i})_i)$ 在非负锥上凹。用 $f^2$ 处切平面上盖 $w^2$ 处的值，且 $\Lambda(w)\le\Lambda(|w|)$ 由磁矩展开。只在 $V$ 内做这一操作，外坐标保持零。在原格先以 $f$ 的格胞积分作切点，$w_i^2/f_i$ 用格胞内 $w^2/f$ 的积分乘一次磁单位上盖。传有限域极限得到
$$
       \Lambda_Y(w)\le \Lambda_Y(f\mathbf1_V)
            -\tfrac12\int_V m_{s,V} f
            +\tfrac12\int_V m_{s,V} w^2/f .
$$
先取有界窗，再作平方逼近即可。最后一项用 $m_{s,V}\le m_s$，前两项用周期体积极限，证得 (2)。

## 同时取得高频衰减

记 $R$ 为 $V$ 上乘以 $m_s/f$ 的算子，$\mathcal G$ 为[全频二次上盖](../band/grid.md)在 $V$ 的压缩，按任一固定的正恒场选二次权，向外扩固定宽度使用。于是除了 (2)，另有
$$
       \Lambda_Y(w)\le (K+o_V(1))|V|+\tfrac12(w,\mathcal G w).
$$
$K$ 是固定常数。对任意 $0<\eta<1$，存在同一正算子 $\mathcal C$ 使
$$
 \boxed{\begin{aligned}
    \Lambda_Y(w)&\le
       \big[(1-\eta)(P_a(s)-sN/2)+\eta K+o_V(1)\big]|V|
                                 +\tfrac12(w,\mathcal C w),\\
       \mathcal C&\preceq (1-\eta)^{-1}R,\qquad
       \mathcal C\preceq \eta^{-1}\mathcal G .
 \end{aligned}}                                                     \tag{3}
$$
取 $w=(1-\eta)w_1+\eta w_2$，用凸性后分别代两份上盖，对所有拆分取下确界。所得为正二次型，因为代入 $w_1$ 后关于 $w_2$ 有有界可逆的正二次系数，$R$ 有严格正下盖。只用一种拆分便给对应的算子界。故 $\mathcal C$ 是 Hilbert–Schmidt 算子，保留了点乘子和高频衰减两种代价。
