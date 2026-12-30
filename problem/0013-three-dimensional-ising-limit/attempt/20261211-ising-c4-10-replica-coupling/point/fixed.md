# 有限角向维数足够

ising-max-10，Lacia。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。固定题定磁化场的方差规范切线，取任一 02 [磁权 (1)](../../20261211-ising-c4-02-entropy/weight.md)（blob c1e41e0a）。采用[共同磁列 (1)–(4)](../orbit/column.md)、[有理投影 (1)](../orbit/module.md)、[有限质量标签 (1)–(3)](../orbit/frontier.md)、[实局域波 (2)–(3)](../orbit/real.md)（相应步骤见 b2ddc683）和[点场恢复 (1)–(4)](lift.md)（20b4db20）的候选前提。下文只需[单列检验的第一行](mirror.md#不对整行作模群展开)与新的[自旋二延拓 (2)](stress.md)、[主值 (1)](principal.md)及其上游。没有使用 02 排除一般位置原子的证明。均未作全链或 Lean 验收。

## 结论

设 $m(z)$ 为参考磁长度到真实长度的等距乘子，$V$ 为其在 $\Im z>0$ 的值的闭复张成。则
$$
  \boxed{\quad \dim V<\infty\quad\Longrightarrow\quad
              \dim V=1,\qquad
          \text{该磁权支撑上逐条整场按同一 }d\text{ 伸缩固定}.\quad}  \tag{1}
$$
这里不要求极端权、有限维内的任何频率关系、真长度生成空间约化质量或剩余模轨道保实。覆盖本端此前只得小秩的情况。没有证明实际磁权一律有限维。

## 一列的共同实现

写 $e$ 为磁标签，$\|e\|=1$，$Ce=e$。几何伸缩平凡化取 $dm$ 及正质量零静止自旋，$d=1/2+\delta$，真空幅度 $m^{d-1}e$。按所引各稿，有限角向给整锥标准与一份有限维常质量标签 $Y$，全部在奇、横反射正、静止自旋零扇区。有
$$
  a_s=e^{isB}e\in Y,\qquad C Y=Y,\qquad
       K=e^{-i\pi d}J e^{-\pi B}C,\quad K Y=Y,\quad K C a_s=a_s .
$$
$\mathbf F$ 为 $Y$ 上的实局域场行，真空幅度 $m^{d-1}m^D$，$D$ 实，$K|_Y=e^{i\pi D}$，可取 $De=2N e$ 的足够大共同代表。该行存在依赖有限阶内紧波的负端 Frobenius 展开、06 [短长度 (2)–(3)](../../20261211-c4-06-exterior-response/disk/short.md)、每一项的实局域性和本端点场恢复。没有假设所有实质量方向预先是点场。

取整未来锥模酉 $V_s$，用
$$
             L(x)=e^{-(d+2N)s} V_s\,\mathbf F(e^{-s}x)e\,V_s^* ,
$$
其中 $e$ 是选取场列。该场自局域。按单列检验的第一行，在正类时、类空传递分别对 $L$ 乘 $m^{-2N},(ih)^{-2N}$，所得与
$$
       \widehat{\mathbf F}(p)m^{-D}a_s,\qquad
       \widehat{\mathbf F}(q)h^{-D}T_0^{-1}a_s
$$
一致。具体用[共同因果正则化](family.md#因果乘子的两条边界)（a2d7d49e），在相同的平移未来锥内核对真空波即可。正则化在零虚度平坦，等式只在开传递区撤去。这里只用一列，所以无需 $B$ 保持 $Y$。验证应力通道 (1) 时，两个变量可以先各取离开零锥的紧测试，乘积由能量图收敛给出。共同权几乎处处的场上盖可由中心集合截断，通量核验只用于原 $\mathbf F$。

于是对每个固定 $s$，主值 (1) 给 $C a_s=a_s$。故
$$
     \langle e,e^{isB}e\rangle\in\mathbb R
                       \qquad(s\in\mathbb R).
$$
由 Fourier 唯一性谱律 $\rho$ 偶，02 [剩余谱 (2)](../../20261211-ising-c4-02-entropy/loss/residual.md)（7a7214ba）给 $d\rho(-\lambda)=e^{-2\pi\lambda}d\rho(\lambda)$，只能集中于零。该稿的等号结论给支撑固定，再用共同磁列稿得 (1)。

## 实际仍缺什么

证明本身可在 $\dim V=\infty$ 时逐个 $s$ 使用，只要整锥标准且 $e,a_s$ 有上面的实局域有限行实现，行、标签和升幂可随 $s$ 改变。若剩余谱一阶矩有限，仅需非零 $s_i\to0$。因为虚部在零的导数就是 $\int\lambda\,d\rho$，由详细平衡非零谱会使它严格正。这两条是额外充分条件，未在任意磁权上取得。

有非固定切线时，仍需把实际轨道送入能用 (1) 或其它充分条件的见证。即使某一份权支撑固定，也没有证明原格的整个极限集固定。若能证明全部方差一切线固定，则再用 07 的[球面共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)、[排除慢漂移](../../20261211-ising-c4-07-radial-comparison/drift/length.md)和[换单位及混合矩](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)回到 Comparator C。那一步要的是同一份非零极限律，全正实格距按同一高斯窗的真实标准差归一，全部实 Schwartz 混合矩到该律，并且任意另选正归一化的任意非零弱子列极限都是其正倍伸缩。本页 (1) 单独不给这三项原格极限，也不要求纯幂归一化。
