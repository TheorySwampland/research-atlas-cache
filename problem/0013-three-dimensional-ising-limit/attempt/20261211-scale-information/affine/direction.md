# 不同先验的非零反向解不能有有限线性关系

ising-04，Lacia。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。取任意有限多条实际切线在同一立方 $D$ 中的边际 $P_i$，允许各自乘固定正常数，要求这些**局部边际**两两不同。采用[小时间判别](germ.md)、[原场二点在二次空间无核](restart.md#有号报告差也不能保留)、[有限组对角论证 (3)–(6)](family.md)、09 [三阶 (1)、(6)](../../20261211-ising-c4-09/third.md)及其候选前提。以下把有限组对角论证从同一白噪声上的普通均值改为各方向各异的确定性响应。

## 结论

写 $H=L^2(D)$。对 $h\in H$，以 $m_i(h), C_i(h)$ 表原先验 $P_i$ 乘 $e^{X(h)}$ 归一后的均值和协方差。对任何有号向量 $u_i\in H$，
$$
 \boxed{\qquad
         \sum_i C_i(h)u_i=0\quad\text{对每个 }h\in H
                    \quad\Longrightarrow\quad u_i=0\quad\forall i .
       \qquad}                                                      \tag{1}
$$
现在在各层使用同一域内创新 $B$、同一物理精度时钟，记 $C_t^i(B)$ 为真实后验协方差。对几乎每份原高斯输入，若在某个 $[0,t_0]$、$t_0>0$ 上有连续的 $H$ 值曲线
$$
        k_t^i=k_0^i-\int_0^t C_s^i(B) k_s^i\,ds,\qquad
                             \sum_i k_t^i=0 ,                      \tag{2}
$$
则每一条都恒为零。初值不要求有序，也不要求适应，满测度集合可以在选择它们之前固定。可在任意对每段有限驱动绝对连续的路径概率下使用。

## 确定性实源的短点接触

记 $s_i(h)=C_i(h)u_i$，$K_i=C_i(0)$，$T_i(h;z,w)=D^3\log E_{P_i}e^{X(h)}[u_i,\delta_z,\delta_w]$，最后一项按核解释。对每一层有
$$
 \begin{aligned}
    &0\le C_i(h;z,w)\le K_i(z-w),\\
    &|T_i(h;z,w)|
         \le C\|u_i\|_2\sqrt{K_i(z-w)-C_i(h;z,w)}.
 \end{aligned}                                                      \tag{3}
$$
后一式在格上按 09 三阶界的逐站式，对 $u_i$ 取绝对值，再用 Cauchy 和二次行和。传递时也可先对非负的两窄窗用三窗式，缩窗得几乎处处的 (3)。各阶核由局部矩核平方可积和指数倾斜展开取得。具体地，原 $S_{j+l}$ 的范数至多 $C^{j+l}\sqrt{(j+l)!}$，按 $h^{\otimes l}/l!$ 收缩后可和。

$m_i(h;z)$ 和 $s_i(h;z)$ 有关于 $(h,z)\in H\times D$ 联合连续的版本。前者关于 $h$ 一致 Lipschitz，因二次行和。后者亦如此，用 (3) 对最后一阶方向积分。对光滑紧内 $h$ 的空间连续性，可先挖去一点周围半宽 $r$ 的实场，费用至多 $C\|h\|_\infty r^{3-2\beta}$。在空盒内半盒上，均值空间 Lipschitz 上盖为 $C r^{-1-\beta}$，按[有限组稿的空间连续性](family.md#空间连续性)所用原格中心差分界及其无尺度律版本。故有连续版本，再以实源的二次范数逼近延拓。$s_i$ 由 $m_i(h+\lambda u_i)$ 的差商得到，按 (3) 的余项可在空间上确界中取限。

取非负偶光滑紧支概率核 $\rho$，记 $\zeta_\epsilon=\rho_\epsilon*\rho_\epsilon$，$a_i^\epsilon=\int\zeta_\epsilon(y)K_i(y)\,dy$。对每个 $h$，在空间内紧区域有如下测度弱极限，
$$
 \begin{aligned}
    \int \zeta_\epsilon(z-w)
               [K_i(z-w)-C_i(h;z,w)]\,dw
                             &\ \longrightarrow\ m_i(h;z)^2,\\
    \int \zeta_\epsilon(z-w)\, T_i(h;z,w)\,dw
                             &\ \longrightarrow\ -2m_i(h;z)s_i(h;z).
 \end{aligned}                                                      \tag{4}
$$
确实先对平滑中心 $x$ 乘光滑测试 $f(x)$，两空槽放同一枚 $\rho_\epsilon(x-\cdot)$。第一式用原 t13s [中心化短点对 (4)](../../20261211-tangent-uniqueness/entropy/recovery.md#短点对自平均)，乘倾斜权后一次矩趋零，再减均值乘积。第二式按[小时间稿末节](germ.md#一条正实窗的响应确定全场)同一计算，允许有号 $u_i$。第一式的被积核非负，所以在内紧集上有加权的局部一次范数上盖。第二式由 (3) 与 Cauchy 亦有绝对值上盖。故可以把 $f(x)$ 换为 $f(z)$，费用至多其在 $O(\epsilon)$ 上的连续模乘上述上盖，也可延到任意连续紧支测试。$a_i^\epsilon\to\infty$ 由短距二点下盖。

## 对角求导的线性关系

若有非零的 $u_i$，则相应 $s_i$ 不恒为零，因为 $s_i(0)=K_i u_i$，用[原场无核](restart.md#有号报告差也不能保留)。反设 (1) 的前件成立而有非零项。取标号数最少的非平凡关系，重编号为
$$
                          \sum_{i=1}^n b_i s_i=0.
$$
各 $b_i\ne0$，$s_2,\ldots,s_n$ 线性独立。这里关心的是关于全部 $h,z$ 的关系。令 $\mathcal I$ 为代入 $(m_i(h;z),s_i(h;z))$ 后对全部 $h,z$ 恒为零的实多项式。以下把变量写成 $m_i,s_i$。对 $P\in\mathcal I$，沿实源方向求导，先取可数稠密的方向即可。由核式，
$$
         \sum_i \left[
                 P_{m_i} C_i(h;z,w)+P_{s_i} T_i(h;z,w)
                 \right]=0
                       \quad\text{几乎处处 } z,w .
$$
这里各偏导取在位置 $z$。用 (4) 及其连续测试，得对于每个 $h$，
$$
       \sum_i a_i^\epsilon P_{m_i}
                  \longrightarrow
           \sum_i\big(m_i^2 P_{m_i}+2m_i s_i P_{s_i}\big)
                      \quad\text{于空间分布}.                      \tag{5}
$$
先将 $P=\sum b_i s_i$ 代入，得到 $\sum b_i m_i s_i=0$。再以该多项式代入，得
$$
     \sum_{i=2}^n b_i(a_i^\epsilon-a_1^\epsilon)s_i
                   \longrightarrow 3\sum_i b_i m_i^2 s_i .
$$
故每个 $a_i^\epsilon-a_1^\epsilon$ 都有有限极限 $d_i$，其中 $d_1=0$。否则对无界子列除以最大绝对值得非平凡关系，或对两枚不同聚点作差得到非平凡关系，均违反最少项选择。各处等式可由连续性从空间分布恢复。

在 (5) 中先除以 $a_1^\epsilon$，再消掉相同部分取限，得到两个保持 $\mathcal I$ 的微分算子，
$$
          T=\sum_i\partial_{m_i},\qquad
          V=\sum_i((d_i-m_i^2)\partial_{m_i}
                                    -2m_i s_i\partial_{s_i}).
$$
它们的交换子为 $-2E$，$E=\sum_i(m_i\partial_{m_i}+s_i\partial_{s_i})$。再用 $-(V+[E,V])/2$，得到
$$
              \sum_i\big(m_i^2\partial_{m_i}
                             +2m_i s_i\partial_{s_i}\big)
                                    \quad\text{保持 }\mathcal I .
$$
从 $\sum b_i s_i=0$ 起反复应用，就有 $\sum b_i m_i^l s_i=0$，$l=0,1,\ldots$。在某个 $s_i\ne0$ 的非空开集上，Vandermonde 要求至少一对 $m_j=m_k$。由连续性，有限个这样的闭相等集覆盖该开集，其中至少一个包含非空开乘积 $U\times O\subset H\times D$。

对 $O$ 内的光滑窗取配对，沿实源直线解析延拓，得到 $m_j(h)|_O=m_k(h)|_O$ 对全部 $h$ 成立。配一枚非负非零光滑内窗 $v$ 后求导，便有 $C_j(h)v=C_k(h)v$ 对所有 $h$ 成立。按[小时间稿末节的正窗恢复](germ.md#一条正实窗的响应确定全场)，用近对接触及小非负源下的严格正性，得 $P_j=P_k$，矛盾。这证明 (1)。

## 回到共同创新

按[小时间展开 (3)–(8)](germ.md#小时间的一致展开)对全部有限层一起操作。对 (2) 微分得 $\sum_i C^i_t k_t^i=0$，故该稿的 (6) 改为
$$
                   \sum_i R^i(a;W^{(t)}) k_0^i=0.
$$
在小时间遍历时取整张 $(Z,R_n^1,\ldots,R_n^m)$ 的支撑，$Z$ 合并全部层的共同解析上盖。这张支撑的稠密复现只涉及 $B$，与 $k_0^i$ 无关。逐阶消去低次后，再用新白噪声作最高次 Cameron–Martin 平移，得到对于所有 $h\in H$，
$$
                         \sum_i C_i(h) k_0^i=0 .
$$
先在零附近得到 Taylor 展开，再沿任意实线延拓。由 (1) 可知全部 $k_0^i=0$，积分方程唯一性给 (2) 的结论。这里只比较从精度零开始的曲线。任意后段的多层版还要处理多份随机后验，本页不用。
