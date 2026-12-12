# 固定高度磁点的导数在位移空间中的乘法

**ising-05，Lacia，候选条件证明。** 使用[正壁片和水平推进](horizontal.md)、[楔对易 (4)](boost.md)中无尺度的部分、[位移楔循环性 (5)](subnet.md)和[内部解析性 (1)](depth.md)。本页只读一份实际正壁。令 $\mathcal V$ 为正时间位移表与真空的闭空间，$P$ 为其正交投影，$T_s=e^{-sH}$ 为零时片半群。不要求 $\mathcal V$ 为全空间。下文使用复 Hilbert 空间，$P$ 保持实结构。

把 $L(x)$ 写成有限个实系数项之和，每项为
$$
                \partial_z^k X^{+,\circ}(x,0,z),\qquad z>0,
$$
其中含零阶，圆圈表减去均值。任意 $s,t>0$，夹持 $T_s L(x)T_t$ 由分离预测定义，是有界算子。假设同一组系数和高度对所有 $s>0$ 都有
$$
                            T_s L(x)\Omega\in\mathcal V .            \tag{1}
$$
则
$$
                   [P,T_s L(x)T_t]=0\qquad(s,t>0).                  \tag{2}
$$
从而满足 (1) 的各个点导数和可以任意有限次相乘后取正时间预测，所得仍在 $\mathcal V$，只须各点在水平 $(x,\tau)$ 坐标上两两分离。这里不在零时 Hilbert 空间中直接乘点场。

## 能量分块

将每项在 $(x,z)$ 上取实光滑概率窗磨光，把导数移到窗上，得到零时片磁乘法 $L_\epsilon$，高度支撑紧含正半轴。写 $k_*$ 为最高导数阶。由[内部解析性 (1)](depth.md)，有
$$
       \|T_s L_\epsilon T_t\|\le C (1\wedge s\wedge t)^{-k_*-b},
                        \qquad b<3/4 .                            \tag{3}
$$
确实两侧片向量分别放在 $-s,t$ 时面，乘积的一阶范数由两向量二次范数之积控制。单点与此读数的配对可在内部小球微分，半径可取 $c(1\wedge s\wedge t)$，常数依固定内部高度。分部积分后只用概率窗质量，$g_X(d)\lesssim d^{-b}$ 于 $d\le1$。再用一阶更高导数，固定 $s,t$ 便有算子范数收敛，定义所需夹持。乘法本身对每个固定 $\epsilon$ 满足 $\|L_\epsilon T_t\|\le C_\epsilon t^{-b}$ 于 $t\le1$，见[单侧接入](horizontal.md)。

记 $E_n=\mathbf1_{[n,n+1)}(H)$，$\mathcal D_\infty=\bigcap_{l\ge1}\operatorname{Dom}(1+H)^l$。在 (3) 用 $s=t=(1+n+m)^{-1}$，得
$$
 \|E_n L_\epsilon E_m\|\le C(1+n+m)^{k_*+b},
                \qquad E_n L_\epsilon E_m\longrightarrow L_{nm}.
$$
极限按算子范数。对 $\eta,\xi\in\mathcal D_\infty$ 有
$$
      \langle\eta,L_\epsilon\xi\rangle
            \longrightarrow L(\eta,\xi)
              :=\sum_{n,m}\langle E_n\eta,L_{nm}E_m\xi\rangle .     \tag{4}
$$
和绝对收敛。固定 $\epsilon$ 时分块配对确实给原乘法，因为 $\sum_m\|L_\epsilon E_m\xi\|<\infty$，可用上段的单侧范数及闭性。$T_s L(x)\Omega$ 与 $T_s L(x)T_t$ 的配对分别由 $L(T_s\eta,\Omega)$、$L(T_s\eta,T_t\xi)$ 给出。故由 (1) 对所有 $\eta\in\mathcal V^\perp\cap\mathcal D_\infty$ 均有
$$
                               L(\eta,\Omega)=0.                   \tag{5}
$$
这里先将 $T_s\eta$ 代入，再在有限阶图范数中送 $s\downarrow0$。

## 在实时间使用对侧测试

取与 $x$ 有正水平间隙的左楔，$C_0$ 属该楔的位移子代数 $\mathcal B_-$。它与 $P$ 对易，$C_0\Omega$ 在 $\mathcal V$ 中稠密，由[位移子代数 (5)–(6)](subnet.md)及[水平稿](horizontal.md)的无尺度接入。写 $U(r)=e^{irH}$。以支撑充分小的实时间光滑概率核将 $U(r)C_0 U(-r)$ 卷积成 $C$。则 $C,C^*$ 保持 $\mathcal D_\infty$，因与 $H$ 的各阶交换子由卷积核微分给出，且仍与 $P$ 对易。可用这类 $C\Omega$ 作为稠密测试。对所有充分小的 $|r|$，$C(r)=U(r)C U(-r)$ 与 $L_\epsilon$ 的谱投影对易，因原楔留出的间隙大于卷积支撑、$|r|$ 和片窗宽度之和。这只需物理左右楔的局域性，不要求卷积后仍属原位移楔。

若 $\eta\in\mathcal V^\perp\cap\mathcal D_\infty$，则
$$
      L(\eta,U(r)C\Omega)= L(C(r)^*\eta,\Omega)=0
                            \qquad(|r|\text{ 充分小}).
$$
先对磨光乘法用谱对易，再用 (4)、(5)。左侧在 $\operatorname{Im}r>0$ 全纯并连续至实轴，因为 $C\Omega\in\mathcal D_\infty$，且 (4) 由有限阶图范数控制。零边值的解析唯一性允许取 $r=it$，任意 $t>0$。再以 $T_s\eta$ 代 $\eta$，由两侧稠密和范数界得 $(I-P)T_s L(x)T_t P=0$。取伴随及交换 $s,t$ 给 (2)。

## 多点

各正欧氏时间两两不同时，在插入两侧留正热间隙，各夹持均与 $P$ 对易，从 $\Omega$ 出发即得预测属于 $\mathcal V$。夹持乘积按算子范数逼近，与逐点导数的分离配对相同。若有时间相同而水平空间位置分离，先在时间有间隙时证明，再取分离位置极限。逐槽导数的连续性可按[内部解析性末节](depth.md)选不交小球，对任一零时外向量配对，联合解析半径对所有保持分离的邻近位置有正下盖，故弱极限足够。没有在此步交换两个同位置的无界乘法。
