# 可见谱端的极限为正线性泛函的混合

用 [极限测度上的磁荷谱](effective.md#正测度上的实荷及可见谱)、[有号磁荷的上半平面性质](../../20261211-scale-rigidity/zero/phase.md) 及 [01 端对称路径 (2)](../../20261211-c4-01-dilation-order/phase/path.md#定理) 的候选前提。$\sigma$ 是固定紧支、质量有限、$D(\sigma)$ 有限的非负 Radon 测度。令 $\bar F_Z(\sigma)=1$。省略场下标。对磁荷谱 $\omega_\sigma$ 记
$$
        p=\tfrac12\omega_\sigma(\{1\})
                   =\lim_{\epsilon\downarrow0}\epsilon J((1-\epsilon)\sigma).
$$
允许实际配分的无穷多根趋向同一端点。$p>0$ 表示顶点在磁荷中留下正质量。

## 极限

对任一有限正分拆 $\sigma=\sigma_1+\cdots+\sigma_m$，存在总质量 $p$ 的唯一非负测度 $\Pi$，支在概率单纯形 $\Delta_m$ 上，使
$$
 \boxed{\quad
    \lim_{\epsilon\downarrow0}\epsilon
       J\left(\sum_{i=1}^m(1-\epsilon x_i)\sigma_i\right)
         =\int_{\Delta_m}\frac{d\Pi(\ell)}{\sum_i \ell_i x_i}
                                                    \quad(x_i>0).
 \quad}                                                            \tag{1}
$$
各阶关于 $x$ 的导数在正域内局部一致收敛。分拆加细时，按合并坐标推前后所得测度一致。对 $\Pi$ 支撑中的每一点，
$$
                   \sum_i a_i\ell_i
                             \le\bar F\left(\sum_i a_i\sigma_i\right)
                                \qquad(a_i\ge0).                    \tag{2}
$$
即每一份线性泛函都对 $\sigma$ 取等且被首根倒数控制。

还存在一份质量 $p$ 的正测度 $\alpha\ll\sigma$，使
$$
 \boxed{\quad
   \epsilon^2 DJ((1-\epsilon)\sigma)[h]
                   \ \longrightarrow\
           \int\frac{dh}{d\sigma}\,d\alpha
                           \quad\text{一致于所有 }0\le h\le\sigma .
 \quad}                                                            \tag{3}
$$
特别 $\int\ell_i\,d\Pi=\int(d\sigma_i/d\sigma)\,d\alpha$。这里的绝对连续性是混合后的第一矩，不要求 $\Pi$ 的每份泛函有共同有界密度。

## 极限存在性

对 $0\le\sigma_i\le\sigma$，多变量 $J(\sum z_i\sigma_i)$ 在 $|z_i|<1$ 上由非负混合级数给出，绝对值被 $J(r\sigma)\le r|\sigma|/(1-r^2)$ 控制，$r=\max|z_i|$。这里用到了 $\sum_i\sigma_i=\sigma$。还需其在每个 $\Im z_i>0$ 上的 Pick 延拓。先对满足每一门槛 $P_\delta<\infty$ 的子测度分拆，用共同的光滑磨光。由 [有界根数严格序稿](count.md#任一大截断的根能被固定试验看见) 和 [极限谱](effective.md#正测度上的实荷及可见谱)，只要所取子测度的 $\bar F\le1$，各个 $r<1$ 上最终有同一收敛的实体上盖，可传递复盘上的正级数。上半平面部分用有号磁荷表示和正实场值的有界性在 $\mathbf z=\mathrm i\mathbf1$ 控制正规族。具体地，正虚部的 Harnack 和全纯函数的实部估计逐个有限重叠小球传到紧集。每次延拓由两域交集上的唯一性确定。对一般 $\sigma$，再取 [Egorov 子测度](threshold.md#去掉小质量给试验选择全部门槛) 递增趋向 $\sigma$，每一份子测度按 $d\sigma_i/d\sigma$ 同比例分配。上述两域的证明不变。特别地，$z\mapsto J(\sum_i (1+z x_i)\sigma_i)$ 对正实 $x_i$ 是上半平面 Pick 函数，在零左侧一小实区间有实解析延拓。

由单变量 Herglotz 表示，若 $L$ 是这样的 Pick 函数，则 $\lim_{\epsilon\downarrow0}\epsilon L(-\epsilon)$ 存在，等于其表示测度在零的原子质量。确实零左侧的开间隙没有测度，零附近剩余积分中 $\epsilon/(s+\epsilon)$ 对 $s\ge0$ 一致有界，远离零处的线性项及扣项贡献趋零。这给 (1) 左侧的存在性。将其记为 $U(x)$。对 $\Re x_i>0$ 的任一复紧集，$|1-\epsilon x_i|\le1-c\epsilon$，故上述正级数上盖给局部一致有界性。由实点极限的唯一性，得到局部一致全纯收敛及全部固定阶导数收敛。

## 交换对称与齐次性

$U$ 满足 $U(t x)=t^{-1}U(x)$，$U(\mathbf1)=p$，且在开正锥上 $(-1)^k D^k U$ 的全部坐标系数非负。最后一点直接对原先幂级数逐项微分再传极限。若 $p=0$，利用逐坐标非增及齐次性，$U=0$。若 $p>0$，定义
$$
       c_{i_1\ldots i_k}
           =\frac{(-1)^k}{k!\,p}
                 \partial_{i_1}\cdots\partial_{i_k} U(\mathbf1),
                          \qquad c_{\varnothing}=1.
$$
一次齐次恒等式的相应微分给
$\sum_{i_{k+1}} c_{i_1\ldots i_{k+1}}=c_{i_1\ldots i_k}$，因为 $D^k U$ 的齐次次数是 $-1-k$。故每个 $k$ 的表都是交换对称的概率表，且彼此相容。

取长度 $n$ 的概率表，读其中各符号频率组成的随机向量 $\ell^{(n)}$。由交换对称，不放回读 $k\le n$ 个位置的概率正是 $c_{i_1\ldots i_k}$，有放回读取的差至多 $k(k-1)/(2n)$。沿子列取频率向量的分布极限，乘 $p$ 即得测度 $\Pi$，所有矩都由 $c$ 给出，故它唯一。将 $(\ell\cdot x)^{-1}$ 在 $\mathbf1$ 附近展开，Taylor 系数逐个相同，解析延拓给 (1)。细分相容性同样来自唯一性。

为证 (2)，写 $h=\sum a_i\sigma_i$，$a_i\ge0$。当 $0\le t<1/\bar F(h)$ 时，首根次可加性给
$$
        \bar F\big((1-\epsilon)\sigma+\epsilon t h\big)
                   \le1-\epsilon(1-t\bar F(h)).
$$
因此相应 $J$ 乘 $\epsilon$ 后仍有共同上盖。对 $t$ 在零的 Taylor 展开非负，按 (1) 任意固定阶的极限系数为 $\int(\ell\cdot a)^k d\Pi$。由部分和上盖，$\Pi$ 支撑不能有 $\ell\cdot a>\bar F(h)$ 的点。先对非负有理 $a$ 使用，再用连续性即得 (2)。

## 第一矩在全部子权上的一致性

写 $L(t)=J(t\sigma)$，$D_h(t)=DJ(t\sigma)[h]$，$0\le h\le\sigma$。对 $0\le t,s<1$，令
$$
     K(t,s)=\frac{L(t)-L(s)}{t-s},\qquad K(t,t)=L'(t).
$$
有如下两点平方根估计，对任意 $a,b\ge0$，
$$
 \left|a\sqrt{D_h(t)}-b\sqrt{D_h(s)}\right|^2
              \le a^2 K(t,t)+b^2 K(s,s)-2ab K(t,s).                \tag{4}
$$
在有限图用远站 $o$ 的虚磁化代替 $J$，并除以正的零场远端二点。由 [对称路径 (2)](../../20261211-c4-01-dilation-order/phase/path.md#定理) 取两源 $\mathrm i t\sigma,-\mathrm i s\sigma$，再除以两份角配分。右侧 $K$ 是按终端站权 $\sigma$ 的 Gram 核。按 $h$ 代替该站权给被它控制的正半定核，其对角为 $D_h$，因为在两参数相同时按第二源的该方向微分即可。两点向量之差的平方及反三角式给 (4)。格上可先耗尽再送远站到无穷远，随后经固定窗的实际切线传递。对正测度采用本稿第一节的共同逼近。此处只取 $t,s<1$ 处的磁荷及其导数，在有限多个被支配方向上均由正幂级数局部一致收敛。也可单独用 [01 端逐端路径等式 (1)](../../20261211-c4-01-dilation-order/walk/ray.md#正交与端点分布) 的核正性。

由磁荷正谱，
$$
     K(t,s)=\int\frac{1+\lambda ts}{(1-\lambda t^2)(1-\lambda s^2)}
                                                        d\omega_\sigma(\lambda).
$$
在 (4) 取 $a=1-t,b=1-s$。右端是两组函数
$$
       \left(\frac{1-t}{1-\lambda t^2},
                      \frac{(1-t)t\sqrt\lambda}{1-\lambda t^2}\right)
$$
在 $L^2(\omega_\sigma)$ 中的平方差。两项有共同常数上盖并各自逐点收敛，故当 $t,s\uparrow1$ 时右端趋零。于是 $(1-t)^2 D_h(t)$ 的收敛对 $0\le h\le\sigma$ 一致，因为 $(1-t)^2K(t,t)$ 有共同上盖。

在每一固定 $t<1$，该一次正泛函在 $\sigma$ 质量范数趋零的子权上趋零。确实每个固定次的多项式 $M_k$ 在质量收敛且三点能量量纲有共同上盖时连续，极化给每个固定次方向导数的连续性，级数尾由 $K(t,t)$ 控制。因此 $h=\mathbf1_E\sigma$ 时得到关于 $\sigma$ 绝对连续的有限测度。上述一致收敛即给测度的总变差收敛和 (3)。总质量是 $p$，因为 $\epsilon^2 K(1-\epsilon,1-\epsilon)\to p$。

## 同一有序场对

若 $(U,V)$ 是 [直接共同短距极限](single.md) 且 $\bar F_U(\sigma)=\bar F_V(\sigma)=1$，则对同一分拆和每个 $x_i>0$，
$$
                 \int\frac{d\Pi_U(\ell)}{\ell\cdot x}
                      \le \int\frac{d\Pi_V(\ell)}{\ell\cdot x}.
$$
这是共同首根前的 $J_U\le J_V$ 取极限。特别有 $p_U\le p_V$。当前没有从这条序单独排除共享的可见谱端。普通根表的计数比较在该端点之后可能遇到无穷多枚隐含根，不能直接按单极点的另一侧读数反推比例。
