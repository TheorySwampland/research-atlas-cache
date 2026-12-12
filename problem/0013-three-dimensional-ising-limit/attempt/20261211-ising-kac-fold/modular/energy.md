# 面磁乘法的能量界和实时间局域网

采用[锐面分隔][sharp]和[单面重建][single]的全部前件，固定最近邻实际磁切线。写 $\mathcal H=L^2(\pi)$，$\pi$ 是零时面迹律，$\Omega=1$，$T_s=e^{-sD}$ 是法向 Markov 半群。这里实时间平移取 $e^{itD}$，与[单面重建][single]的 $U(t)$ 参数相反。令 $N=1+D$，$\mathcal D_\infty=\bigcap_k\operatorname{Dom}(N^k)$。面上测试 $h\in\mathcal S(\mathbb R^2)$，$M(h)$ 是乘以 $X_0(h)$。

## 不损失面积维数的能量界

取[滑动幂界][index]的 $\beta<3/4$，即 $g_X(s)\le C s^{-\beta}$，$0<s\le1$。则

$$
       \|M(h)T_s\|\le C s^{-\beta}p(h),\qquad
       p(h)=\sup_x(1+|x|)^4|h(x)|.
 \tag{1}
$$

确实，把平面分成边长 $s$ 的方块 $K$。每块与另一张时间 $s$ 面相距至少该边长，由[片迹比较][subplane]和面二点核局部可积性，

$$
 E[|X_0(h\mathbf1_K)|^2\mid X_s]
     \le C E|X_0(h\mathbf1_K)|^2
     \le C s^4 g_X(s)^2\sup_K |h|^2 .
$$

开方后对所有块用条件三角不等式，得 $\|T_s(|X_0(h)|^2)\|_\infty\le C g_X(s)^2 p(h)^2$。再用 $|T_s b|^2\le T_s(|b|^2)$ 及自伴性，即得 (1)。这一证明不要求先对任一磁场建立正则变换律。

故对任意 $\beta<p<1$，

$$
                       \|M(h)N^{-p}\|\le C_p p(h).
 \tag{2}
$$

按 Gamma 积分表示 $N^{-p}$，先在 $s$ 有正下限时积分，随后用 (1) 及乘法算子的闭性。特别地，$\mathcal D_\infty$ 在 $M(h)$ 的定义域内。实 $h$ 时这还是一个核，即限制到其上再闭包为原自伴算子。确实，对任意有界 $b$，$T_s b$ 在 $\mathcal D_\infty$ 内，有同一上确界控制且 $L^2$ 趋于 $b$，故 $M(h)T_s b\to M(h)b$。有界函数由截断在图范数下稠密。

## 实时间测试及自伴性

对 $F\in\mathcal S(\mathbb R^{1+2})$ 写

$$
          \phi(F)\xi=\int_{\mathbb R}e^{itD}M(F(t,\cdot))
                                    e^{-itD}\xi\,dt ,
                  \qquad \xi\in\operatorname{Dom}(N^p).
 \tag{3}
$$

由 (2)，$\|\phi(F)N^{-p}\|$ 受一个固定的 Schwartz 半范数控制。时间移位把 $F$ 换为平移后的测试。对 $\xi\in\mathcal D_\infty$，写 $e^{isD}\phi(F)\xi=\phi(F(\cdot-s,\cdot))e^{isD}\xi$，右边可逐阶强微分。故该域对 $\phi(F)$ 不变，$[D,\phi(F)]=i\phi(\partial_t F)$，所有阶图范数也有连续半范数估计。

若 $F$ 实，则 $\phi(F)$ 在 $\mathcal D_\infty$ 上本质自伴。写 $R_\lambda=(1+\lambda N)^{-1}$，有

$$
          \|[R_\lambda,\phi(F)]\|
        =\lambda\|R_\lambda [N,\phi(F)] R_\lambda\|
        \le C_F\lambda^{1-p}.
$$

等式先在公共域上成立。$\operatorname{Dom}(N^p)$ 包含于该限制的闭包定义域，由 (2) 和谱截断。若 $\phi(F)^*v=\pm i v$，把上式与公共域配对，可得
$\|\overline{\phi(F)} R_\lambda v\mp iR_\lambda v\|\le C_F\lambda^{1-p}\|v\|$。对称算子使左边至少为 $\|R_\lambda v\|$，故 $v=0$。

## 与 OS 重构的一致

(3) 的真空矩为温和分布。对固定空间测试，用时间差作变量，谱定理把各段的平移解析延拓到有正虚部的时间差。这里从左到右采用递增的虚时间。为明确边值，给每个正序间隔加 $i\delta_j$ 时，在相邻两份场之间插入 $T_{\delta_j}$。在时间变量用任意乘积 Schwartz 测试积分，结果就是

$$
       \langle\Omega,\phi(F_1)T_{\delta_1}\phi(F_2)\cdots
                          T_{\delta_{n-1}}\phi(F_n)\Omega\rangle.
 \tag{4}
$$

对右侧真空向量版本也成立，最左还可加一个 $T_{\delta_0}$。$(2)$ 给严格正间隔时的绝对积分。各 $T_\delta$ 在所有 $\mathcal D_\infty$ 图范数上压缩并在 $\delta\downarrow0$ 时强趋恒等，所以 (4) 给所述分布边值及统一半范数界。纯虚时间的值由面 Markov 性恰为欧氏 Schwinger 函数的空间卷积。由所取的标量 OS 重构前件，原重构的 Wightman 分布延拓到同一管中，在这些点有相同值。因此由解析唯一性与边值，它们就是 (3) 的真空矩。关于所用的重构、谱与管解析性质，可参照 [Gubinelli，讲义 1，§1.2、§2 和定理 2.6][os]。这里不把一般 Wightman 场自动当成有界算子的局域网。

(3) 的场多项式真空向量张成的 $\mathcal D_0$ 稠密。若 $\xi$ 消去这些向量，则相应的向量配对在全部正虚时间差上亦为零。可把 (4) 的向量版作 Fourier 变换，限制于任意紧能频集，从解析性的 Cauchy–Riemann 方程知内值只是边值乘以各段的谱指数。这也说明零边值给零内部值。故对任意正 $s_j$ 和实空间窗 $h_j$，

$$
       \langle\xi,T_{s_0}M(h_1)T_{s_1}M(h_2)\cdots
                                        T_{s_{n-1}}M(h_n)\Omega\rangle=0.
$$

令全部 $s_j\downarrow0$，由 Markov 半群在各有限 $L^q$ 上强连续和面磁乘法的全阶矩，乘积趋于零时面多项式。这里的 $L^q$ 强连续先对有界函数用 $L^2$ 连续和有界性再稠密逼近。面多项式因指数矩而稠密，故 $\xi=0$。

又 $\mathcal D_0$ 在时间平移下不变，所以在 $N^p$ 图范数下为核。具体先把任一向量用光滑紧支的时间卷积平滑。平滑算子从 $\mathcal H$ 到该图空间有界，可先用 $\mathcal D_0$ 逼近原向量，再把卷积于图范数下换成平移的有限和，最后用近恒等卷积。故 $\mathcal D_0$ 也是 $\phi(F)$ 的核。重构理论的标量 Poincaré 协变先作用于这些多项式向量，继而作用于实场的自伴闭包。

## 两种局域代数相同

取任一 Minkowski 开区域 $O$。令 $\mathcal W(O)$ 为所有实 $F\in C_c^\infty(O)$ 的 $\overline{\phi(F)}$ 的有界谱函数生成的代数。它也由以下算子生成

$$
   e^{itD}B(M(h))e^{-itD},\qquad
      \{t\}\times\operatorname{supp}h\Subset O,\qquad
      B\text{ 为有界 Borel 函数}.
 \tag{5}
$$

这里 $h$ 取实光滑紧支。先对 (3) 用时间近似单位，在 $\mathcal D_\infty$ 上强逼近固定时刻的面磁乘法。因这是该自伴算子的核，给出强预解式收敛。具体在 $(M(h)\pm i)\mathcal D_\infty$ 这一稠密集上用预解式恒等式，平移后亦然。故 (5) 落在 $\mathcal W(O)$。反过来，若酉 $V$ 与所有 (5) 对易，则对 $\xi,\eta\in\mathcal D_\infty$ 有

$$
                   \langle\phi(F)\xi,V\eta\rangle
                         =\langle\xi,V\phi(F)\eta\rangle
$$

对实 $F$ 成立，因为每个时刻均有相应配对恒等式。由本质自伴性和核性质，$V$ 与闭包及其谱函数对易，故反包含亦成立。

由[薄盒插入 (6)–(8)](../single.md)的乘法情形，相隔一条直线、间距大于时间差的两枚面乘法在实时间演化后对易。分隔线方向任取，因为可在极限中整体旋转测试与分隔面。对紧支的一对严格类空的片，用足够小的子片分割即可。整片的乘法由各片乘法的谱函数生成。因此 (5) 给局域性。由 (3) 及自伴闭包得到协变性。这样 $\mathcal W$ 是由该磁场得到的 Poincaré 协变局域网。下一步的[楔对偶](wedge.md)再识别其与重采样代数的关系。

[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[single]: ../../20261211-tangent-uniqueness/fk/single.md
[subplane]: ../../20261211-tangent-uniqueness/fk/subplane.md
[index]: ../../20261211-tangent-uniqueness/ATTEMPT.md
[os]: https://mgubi.org/docs/teaching/sissa-2026/cqft_lecture_1.html
