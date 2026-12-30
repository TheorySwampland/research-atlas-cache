# 在真实温度曲线上检验分离四点

写 \(u_r=\sum_{Q_r}G_c,\ Q_r=[-r,r]^3\cap\mathbb Z^3\)，其余符号同 [ATTEMPT.md](ATTEMPT.md)。第一节从半方差处直接给出尺度列。第二节从任意高温侧温度出发，检验一个可由齐次磁化曲线读取的充分条件。两节的外端均可保持宏观分离。

## 在同一尺度上改变方差比例

固定 \(0<\theta<1\)。存在四个固定的、支撑两两分离的非负光滑探针 \(f_i\)，都落在主窗 \(w\) 的正平台内。令 \(M_i=\sum_x f_i(x/R)\sigma_x\)，定义
\[
 d_n=\inf_{\beta:\ \theta V_c(R)\le V_\beta(R),\,0\le\beta\le\beta_c}
       \frac{-\kappa_{4,\beta}(M_1,M_2,M_3,M_4)}{V_c(R)^2},
 \qquad R=2^n .
\]
对每个充分大的 \(N\)，有
\[
 \sum_{n\le N} d_n\ \ge\ c_{\theta,w}\log B_c(2^N)-C_{\theta,w}
                    \ \ge\ c'_{\theta,w}\log N-C'_{\theta,w}.           \tag{1}
\]
特别是同一列无穷多个 \(R\) 上，四个分离探针在**整个**方差比例区间 \([\theta,1]\) 都有 \(c_{\theta,w}/\log R\) 缺口。取 \(\theta=1/2\) 即得实际方差减半处的结论。这里用临界方差作共同单位，换成该温度主窗的方差只会提高下界。

沿用临界态已经验证的二幂选尺。记 \(q_n=q_c(2^n)\)，\(B_n=B_c(2^n)\)，\(v_n=2^{3n}q_n^2/B_n\)。在 \(q_{n-j}\le 6^j q_n\ (1\le j\le n)\) 的指标上，内壳几何级数给 \(u_R\asymp R^3 q_n\)。在全部指标上 \(B_{n+1}-B_n\le C2^{3n}q_n^2\)，故 \(\sum_{n\le N}v_n\ge c\log B_N-C\)。每个违反条件的步长 \(j\) 支付至多 \((8/36)^jv_{n-j}\)，总计至多全部和的 \(2/7\)。这些临界输入连同 \(B_c(2^N)\gtrsim\sqrt N\) 可分别在仓内选尺证明及 Duminil-Copin–Panis 的 Remark 1.9 核对。[选尺原式 (3)](../20261205-four-source-bubble/four-point.md) · [泡图下界](https://arxiv.org/html/2404.05700v2#S1.SS2.SSS3)

现固定一个满足条件的 \(n\)，取 \(\delta=2^{-j}\) 充分小，\(j\) 只依赖主窗和 \(\theta\)。内壳估计还给
\[
  u_{\delta R}\le C R^3q_n(6/8)^j .
\]
主窗的正平台提供 \(V_c(R)\ge c R^6q_n\)：可在平台内取一小立方，使其中两点的 \(\ell^1\) 距离小于 \(R\)。\(V_c(R)\le C R^6 q_n\) 则由 \(u_R\) 上盖。任一允许温度下，距离不超过 \(\delta R\) 的点对合计贡献至多 \(CR^3 u_{\delta R}\le\theta V_c(R)/2\)。较远点对总数为 \(O(R^6)\)，MMS 于是给
\[
 q_\beta(\delta R)\ge c_{\theta,w} q_n .                              \tag{2}
\]
这一估计直接来自同温方差；临界点的单调上盖本身无法提供它。

在平台中放四枚小外盒和第五枚盒 \(D\)，固定边长均为 \(c_\theta R\)，使各外盒到 \(D\) 的距离在固定正倍数的 \(R\) 以上、\(\ell^1\) 距离小于 \(\delta R\)。四个 \(f_i\) 分别支撑在外盒内且有正平台。对任选四个外端及 \(D\) 内的站，(2)、MMS 和临界选尺给每根同温磁腿 \(\asymp_{\theta,w} q_n\)。在这一温度使用有限图首碰不等式，确定站权取 \(1_D\)，再作自由边界耗尽。其分子至少 \(cR^6q_n^8\)，分母至多 \(C q_n^4 R^3 B_\beta(R)\)，其中 \(B_\beta(R)=\sum_{Q_R}G_\beta^2\)。外端求和并归一得到
\[
 \frac{-\kappa_{4,\beta}(M_1,M_2,M_3,M_4)}{V_c(R)^2}
 \ \ge\ c_{\theta,w}\frac{R^3q_n^2}{B_\beta(R)}
 \ \ge\ c_{\theta,w}v_n .                                             \tag{3}
\]
因此 (1) 在各温度的**原四点**上成立。若充分大 \(n\) 都有 \(d_n<c/n\) 且 \(c\) 足够小，即与 (1) 矛盾，给出所述尺度列。上一轮正则对数分支的结论覆盖每个大半径，此处允许任意二点振荡。[有限图首碰式 (14)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md#L192-L204)

## 从高温零动量四点取出宏观分离的部分

以下均为最近邻零场无限自由态，\(\beta<\beta_c\)。令 \(\xi\) 为轴向指数相关长度，\(r=\lceil\xi\rceil\)，只考虑 \(r\ge2\) 的近临界区间。写 \(\chi=\sum G_\beta\)、\(H(x_1,x_2,x_3,x_4)=-u_{4,\beta}(x_1,x_2,x_3,x_4)\)，
\[
 D_\beta=\sum_{x,y,z}H(0,x,y,z)=-m_\beta'''(0),\qquad
 g_\beta=\frac{D_\beta}{r^3\chi^2},\qquad
 A_\beta=\frac{D_\beta}{r^3 u_r^2}
          =g_\beta\left(\frac{\chi}{u_r}\right)^2 .                   \tag{4}
\]
\(m_\beta(h)\) 是均匀无量纲场下的单站磁化。\(g_\beta\) 使用指数长度定义重整化耦合，取整只为统一格盒记号。与临界子列相关的振幅还包括两种磁化率之比。

**判据。** 对任意趋近 \(\beta_c\) 的高温序列，若 \(\limsup A_\beta>0\)，则精确临界场有非高斯子列，且存在四个固定、支撑互离的光滑探针供给见证。若 \(q_c(n)\asymp n^{-3/2}(\log n)^a,\ a\ge0\)，同一见证还可先转到实际的方差减半曲线，再由单调性传回临界。证明的要点是排除零动量求和中宏观距离过大和微观端点融合这两种来源。

令四端的最大距离为 \(s\)，最小距离为 \(d\)，均用最大范数。对 \(K\ge1,\ 0<\varepsilon<1\)，有无临界指数假设的真实尾界
\[
 \frac{1}{r^3\chi^2}
 \sum_{\{s>Kr\}\,\cup\,\{d<\varepsilon r\}} H(0,x,y,z)
 \ \le\ C e^{-cK}+C(\varepsilon+1/r)^3.                              \tag{5}
\]
归一化使用同一高温态的 \(\chi\)。在对数振幅增长时，以树图的 \(\chi^4\) 作尾部预算会多付 \(\chi^2/r^3\)，它可能随温度发散。

先证 \(\sum_x e^{b|x|_\infty/r}G_\beta(x)\le C\chi\)，其中 \(b>0\) 为小的绝对常数。沿坐标轴的转移谱支撑给 \(q_\beta(n+m)\le e^{-m/\xi} q_\beta(n)\)。MMS 给 \(G_\beta(x)\le q_\beta(|x|_\infty)\)，内接的 \(\ell^1\) 球给 \(r^3q_\beta(r)\le C\chi\)。在 \(Q_r\) 内指数权有界，在外层用这三式按壳求和即得。相同证明把右边换成 \(C\sum_{Q_r}G_\beta\)，故 \(\chi\le C u_r\)。[正转移与原格长度比较，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

换源给 \(0\le H\le2G_{ij}G_{kl}\)，对三种配对都成立，\(G_{ij}=G_\beta(x_i-x_j)\)。三式取几何平均，得到 \(H\le2\prod_{i<j}G_{ij}^{1/3}\)。令 \(\widetilde G(x)=e^{b|x|_\infty/r}G_\beta(x)\)。在 \(L\le s\le2L\) 的壳内，改用 \(\widetilde G\) 后可提出 \(e^{-bL/(3r)}\)。其余三端都在 \(Q_{2L}\)，各配对的乘积在此立方中求和至多 \(C L^3\|\widetilde G\|_1^2\)（一端固定为零，自由平移的那一对至多有 \(C L^3\) 个起点）。对三个配对用 Hölder，再对 \(L=2^j Kr\) 求和即得大距离项。若指定 \(i,j\) 距离小于 \(\varepsilon r\)，利用平移对称重新固定 \(i=0\)，选一个把 \(i,j\) 各配给其余一端的上盖。另两端可以全空间求和，各给 \(\chi\)；\(j\) 至多有 \(C(1+\varepsilon r)^3\) 个取值。对六个候选近对相加即得融合项。这也给 \(0\le g_\beta\le C\)，因 \(s\le r\) 的质量用任一配对直接求和即可。[四点换源恒等式](https://arxiv.org/abs/1912.07973) · [零动量重整化耦合的定义与经典界，§14.1.6](https://webspace.science.uu.nl/~ferna107/papers/root.pdf)

为转回原场，取 \(A_\beta\ge\delta>0\) 的子列。因为 \(\chi/u_r\le C\)，可以固定 \(K\) 大、\(\varepsilon\) 小，使 (5) 的费用低于 \(\delta r^3u_r^2/2\)。于是固定形状的区域 \(\varepsilon r\le d\le s\le Kr\) 中留有至少 \(\delta r^3u_r^2/2\) 的真实四点质量。把第一端在一个边长 \(r\) 的立方内平移，其余端随之平移，留下总量 \(c\delta r^6 u_r^2\)。将整个 \(O(Kr)\) 外盒划成边长小于 \(\varepsilon r/20\) 的小盒。盒的数目与温度无关，抽子列后一个固定四盒组承担固定比例；这四盒有正间距。稍加厚并以光滑非负函数从上覆盖其指标仍互离，由 \(H\ge0\) 保留下界。尺度 \(r\) 的原临界主窗方差是 \(\asymp r^3u_r\)（MMS 壳和的固定倍数比较及正平台），所以得到常数级归一缺口。CJN 单调性逐四端把它传回临界。场紧性及混合矩传递见 [原尝试](ATTEMPT.md)。

在正则对数分支还能把上述四盒放入主窗 \(w(\cdot/R)\) 的正平台。取 \(R=\lceil M r\rceil\)，在平移后纳入四盒，\(M\) 足够大而固定。此时
\[
  \frac{V_\beta(R)}{V_c(R)}
       \le C_w\frac{\chi}{u_R}\le C'_w\frac{u_r}{u_{Mr}}
       \le C''_w M^{-3/2}
\]
于充分大 \(r\)，最后一步由两侧对数幂界求和，比较常数可独立于 \(M\ge1\)（\(a\ge0\)）。将 \(M\) 选到右端小于 \(1/2\)，故 \(\beta\le\beta_{1/2}(R)\)。逐项单调性先传到该点；固定倍数放大只改原方差单位的常数。各探针在 \(R\) 单位下仍可用固定的平滑正包络，取整则由上述留白吸收。

## 一个均匀实场的读数

在上述高温态，给定固定 \(\lambda>0\)，取
\[
                 h_\beta=\frac{\lambda\sqrt{\chi}}{r^{3/2}u_r}.
\]
对真实齐次磁化有
\[
 \frac{m_\beta(h_\beta)}{h_\beta\chi}
   \ \ge\ \frac1{1+\lambda^2 A_\beta/6}.                              \tag{6}
\]
在有限周期盒把均匀场配分函数写成 Lee–Yang 乘积。记正半轴虚零点的模为 \(\alpha_j\)，包括周期重复，\(b_j=\alpha_j^{-2}\) 并按重数计。磁化除以其线性响应为 \(\sum b_j/(1+h^2b_j)\,/\,\sum b_j\)。以 \(b_j/\sum b_j\) 作权对凸函数 \(s\mapsto(1+h^2s)^{-1}\) 用 Jensen。每站零场磁化率、负四阶响应分别为 \(2\sum b_j/|\Lambda|\)、\(12\sum b_j^2/|\Lambda|\)，故下盖为 \(1/(1+h^2D_\beta/(6\chi))\)。固定高温先作热力学极限（零场解析、截断关联可和），再代入真实 \(h_\beta\)，得到 (6)。

所以只要沿一列温度，(6) 左侧低于 \(1-\eta\) 且 \(\eta>0\) 固定，就得到 \(A_\beta\ge6\eta/[\lambda^2(1-\eta)]\)，由 (5) 给出临界分离四点的常数见证。此处没有把 \(\chi\) 默认为 \(u_r\) 的常数倍。若仅知 \(g_\beta\ge c>0\)，还需核对 \(\chi/u_r\)；沿该比值趋零的子列，(4) 及 \(g_\beta\le C\) 明确给 \(A_\beta\to0\)。

反过来，这个实场检验也能读到每一列 \(A_\beta\ge\delta>0\) 的温度。具体地，对**任意预先固定**的 \(\lambda>0\)，沿该列有
\[
              1-\frac{m_\beta(h_\beta)}{h_\beta\chi}
                 \ \ge\ c_\delta\,\frac{\lambda^2}{1+C_\delta\lambda^2}>0. \tag{7}
\]
先由 \(g_\beta\le C\) 知 \(\chi/u_r\gtrsim_\delta1\)。在 (5) 留下的四端周围用一枚 \(0\le f\le1\) 的宽窗覆盖，令其在这块区域为一、支撑体积 \(\le C_\delta r^3\)（探针尺度为 \(r\)）。在同一个高温态写 \(S=\sum f_x\sigma_x,\ V=ES^2,\ U=-\kappa_4(S)\)。平移及 \(H\ge0\) 给 \(U\ge c_\delta r^6u_r^2\)，而 \(V\le\chi\sum f_x\le C_\delta r^3\chi\)、\(U\le2V^2\)。合起来 \(V\asymp_\delta r^3\chi\) 且 \(U/V^2\ge c_\delta\)。

在局域场 \(h f\) 中，Lee–Yang 乘积给
\[
 1-\frac{\langle S\rangle_{hf}}{h V}
       \ge\frac{h^2 U}{6V(1+h^2 V/2)} .
\]
证明可在有限自由盒中进行：沿非负磁源的单变量 Lee–Yang 零点仍全在虚轴，对每个倒数平方权用 \(b_j\le\sum b_j=V/2\)，逐项下估 \(h^2b_j/(1+h^2b_j)\) 后再作自由边界耗尽。接着用 GHS 把这项**线性响应的损失**传到均匀场。具体地，在 \(0\le t\le h\) 时，每一对自旋从零场到 \(tf\) 的截断协方差损失非负，且至多为到均匀场 \(t\) 的损失。乘 \(f_x f_y\)、用 \(f_y\le1\)，对 \(t\) 积分给
\[
      V-\langle S\rangle_{hf}/h
            \le \Big(\sum_x f_x\Big)\,[\chi-m_\beta(h)/h] .
\]
在 \(h=h_\beta\) 处，\(h^2V\asymp_\delta\lambda^2\) 且 \(V/(\chi\sum f_x)\ge c_\delta\)，这就证明 (7)。因而 \(A_\beta\to0\) 与该场单位下的齐次响应趋于线性等价；固定一次 \(\lambda=1\) 即可区分两种情形。

现有反泡图估计在高温全空间给 \(D_\beta\gtrsim\chi^4/B(\beta)\)。代入 (4) 仅保证 \(A_\beta\gtrsim(\chi/u_r)^4 u_r^2/[r^3B(\beta)]\)。例如在 \(\chi\asymp u_r\)、\(q_c(n)\asymp n^{-3/2}(\log n)^a\) 且 \(B(\beta)\asymp(\log r)^{2a+1}\) 时，这个下界仍为 \(c/\log r\)。公式 (5) 消去了提取固定宏观四端所需的额外温度依赖，(6) 所要求的固定非线性响应尚未建立。[反泡图估计的亚临界热力学极限](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md#L196-L208)
