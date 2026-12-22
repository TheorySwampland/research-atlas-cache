# 所有起始半径的原格四阶平方和

用[四点比较函数](majority-barrier.md)在**原来的整数格**取最大值。无需假设场收敛、各阶旋转不变、幂律或共形协变。新增输入是同题[三轴距稿所引用](../../20261209-axial-chord-error/three-radius.md#原模型输入)的[逐点 Yukawa 及格差分估计 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)，沿用该工作稿及其上游的候选状态。末节另给不用这一格点误差率的切线版。

## 结论

在[题定原格](../../../problem.md)上记 $G(x)=E\sigma_0\sigma_x$，$q_t=G(\lfloor t\rfloor e_1)$。令 $f$ 为任一非零非负光滑紧支窗，$S_t=\sum_i f(i/t)\sigma_i$，
$$
   u_f(t)=3-\frac{E S_t^4}{(E S_t^2)^2},\qquad
   h_t=\left(1-\frac{2q_{2t}}{q_t}\right)_+ .
$$
只在充分大的 $t$ 使用 $u_f(t)$。有固定 $\nu>0$ 使
$$
 \boxed{\quad
 u_f(t)^2\le C_f\left[t^{-2\nu}+
         \sum_{\substack{k\in\mathbb Z\\ 2^k t\ge1}}
                  2^{-2\nu |k|} h_{2^k t}\right].\quad}             \tag{1}
$$
于是对全部充分大的 $t$ 和每个整数 $m\ge1$，$T=2^m t$，
$$
 \boxed{\quad
    \sum_{j=0}^{m-1}u_f(2^j t)^2
         \le C_f\left[1+\log_+\frac{tq_t}{Tq_T}\right].
    \quad}                                                         \tag{2}
$$
这里 $\log_+x=\max(0,\log x)$。特别在库仑振幅只损失固定倍数的任意长区间，标准化四阶缺口超过 $\epsilon$ 的二幂档至多 $O_f(\epsilon^{-2})$ 个。左边还可改成四个不同的紧支实窗的混合四阶累积量，各腿除以绝对值窗的标准差后取平方。

令 $\mathcal B_t=\sum_{|x|_\infty\le t}G(x)^2$。再用[原格反泡下盖](../../20261211-critical-magnetic-path/paper/field.tex)及其候选前提，则对 $T\ge2t\ge2$，
$$
      \log\frac{t q_t}{T q_T}
          \ge c\frac{\log^2(\mathcal B_T/\mathcal B_t)}{\log(T/t)}
                      - C .                                      \tag{3}
$$
同题[三个轴距的平方余量 (5)–(6)](../../20261209-axial-chord-error/three-radius.md)处理单个尺度上由平方泡比强迫的下降。(1)–(2) 直接从实际的四个磁窗出发，不把缺口换成其下界才作比较。

## 径向量与原格误差

用[两端投票稿 (4)](majority.md#估计与取整)的尺度估计和上述逐点输入。令
$$
   K(r)=L(r)/r,\quad L(r)=\frac1{4\pi}\int e^{-r\sqrt y}\rho(dy),
   \quad h(r)=1-L(2r)/L(r)
$$
其中 $\rho$ 是非零有限正测度。只用
$$
  |\nabla^\beta (G-K)(x)|\le C_\beta |x|^{-2-|\beta|},
                   \qquad 0\le|\beta|\le4                         \tag{4}
$$
在大距离处成立，允许任意坐标前差分的乘积。对于某个 $0<\gamma<1$ 及 $p=2-\gamma$，有
$$
   K(r)\asymp q_r\quad(r\ge1),\qquad
       c(r/s)^p\le K(s)/K(r)\le r/s\quad(0<r\le s).                 \tag{5}
$$
确实 $q_r\gtrsim r^{-2+\gamma}$，故 (4) 在大整数轴距给相对误差 $O(r^{-\gamma})$。取整由 $L$ 的单调与轴距固定倍比较吸收，小于一处用 $L(0)<\infty$。再用 $|L^{(j)}(r)|\le C_j r^{-j}L(r/2)$，取整的相对误差可取 $O(1/r)$。所以 $h(r)=h_r+O(r^{-\gamma})$ 于 $r\ge1$。

固定一个小的几何常数 $c_0>0$，对 $d$ 大、$r\ge c_0 d$ 置 $a=h(c_0 d/8)$。由 $L$ 完全单调，
$$
      \frac{d|L'(r)|}{L(r)}\le C\sqrt a,\qquad
      \frac{d^j|L^{(j)}(r)|}{L(r)}\le C_j a\quad(j\ge2).            \tag{6}
$$
事实上 $-L'(c_0d/4)\le C a L(c_0d/8)/d$，由 Laplace 积分可将第 $j$ 阶导数上盖为这一项乘 $C_j r^{1-j}$。(5) 给 $L(c_0d/8)/L(r)\le C(r/d)^{p-1}$，$p<2$ 使 $j\ge2$ 时所需因子有界。一次导数用 $|L'|^2\le L L''$。

以 $\Delta_{\rm lat}$ 表六邻点求和减六倍原值。连续径向 Laplace 算子对 $K$ 作用一次、两次分别给 $L''/r,L^{(4)}/r$。由 (4)、(6) 及中心差分的 Taylor 余项，当 $|x|\ge c_0 d$，
$$
 \begin{aligned}
  |\Delta_{\rm lat}G(x)|&\le C(a+d^{-\gamma})K(|x|)d^{-2},\\
  |\Delta_{\rm lat}^2G(x)|&\le C(a+d^{-\gamma})K(|x|)d^{-4}.
 \end{aligned}                                                     \tag{7}
$$
在第一、二行，$G-K$ 的格点误差分别为 $O(|x|^{-4})$、$O(|x|^{-6})$。$K$ 的连续差分截断误差分别受 $C K(|x|)|x|^{-4}$、$C K(|x|)|x|^{-6}$ 控制。

## 九个格镜的选择

交替使用轴向和面对角方向，法向单位化，允许两种朝向。记方向集为 $\mathcal N$。对四枚互异点，沿用[幂律稿 (2)–(5)](majority-barrier.md)的距离 $r_{ij}$、直径 $R$、最近距 $d_i$、重心距 $H_i$ 和对面大小 $D_i$。有固定 $\delta>0$，总可选一枚点 $i$ 和 $n\in\mathcal N$，满足
$$
              n\cdot(x_i-x_j)\ge\delta r_{ij}\quad(j\ne i).
                                                                    \tag{8}
$$
若某个 $H_i/D_i$ 超过幂律稿中充分大的 $2L_0$，指定这枚远点。还可要求以下二者之一。

* $d_i\ge\delta R$。
* 四点分成两对近点，$i$ 在内距较大的一对，两对之间所有距离至少为 $\delta R$。

证明用归一化直径一的紧性。若有一枚远点而其余三点成很小一团，沿远点相对于该团的最大坐标方向取镜即足。其余情形用反证，令可用的统一常数趋零并取位置极限。

* 四点仍互异时，某一方向有唯一的投影极端点。否则每个坐标要么常数，要么两个值各占两次。若两个坐标给不同的二二分组，则这两个坐标之和有唯一最大点。否则至多有两个位置。
* 极限恰有三点时，取区分两个单点的一根轴，两个极端中至少一个是唯一的单点。若极限是三点汇集和一个单点，取区分两者的轴。
* 极限为两对时，取子列使两对中较长的一对标签固定，且其内部单位方向有极限。九个无向法向中，垂直于一个非零向量的至多四个。可选同时不垂直于两团连线和这一内部方向的法向。调整朝向让较长那对在前，取该对中投影较前者。

每一情形都在该列的末尾给出正的统一余量，矛盾。$d_i$ 充分大时可在 (8) 沿法向距 $x_i$ 为 $\delta d_i/2$ 处取最近站镜。取 $c_0$ 充分小，则 $i$ 离镜面至少 $c_0d_i$，其它 $j$ 的镜距至少 $c_0 r_{ij}$。站镜允许整数坐标面及 $x_a\pm x_b$ 为整数的平面，均保持最近邻图。

## 原格最大值

以 $W_{ij|kl}=K(r_{ij})K(r_{kl})$ 重作[幂律稿的比较函数](majority-barrier.md#比较函数)，$B_P=W_P^{1/2}\prod_{P'\ne P}W_{P'}^{1/4}$，$V=B F$，保留三点汇集因子 $F$。再乘上
$$
           P_t=\sum_{i<j}\big[(r_{ij}/t)^\nu+(t/r_{ij})^\nu\big],
                    \qquad 0<2\nu<\gamma .
$$
$\nu$ 还要取到足够小。对固定 $t$，在所有互异格点构形上取 $U/(VP_t)$ 的最大值 $M$，$U=-\kappa_4(\sigma_{x_1},\dots,\sigma_{x_4})$。由四点换源及 (5)，$U\le C\min W_P$，故直径趋于无穷时比值趋零。固定第一点在原点后，正的最大值一定达到。

在最大点按 (8) 选择 $i$，置 $d=d_i,\ a=h(c_0d/8)$。为简写令
$$
             \mathcal E(t)=t^{-2\nu}
                   +\sup_{r>0}\min(r/t,t/r)^{2\nu} h(r).
$$
若 $d$ 有固定上界，$M\le C/P_t\lesssim t^{-\nu}$。若 $a$ 大于一固定小数，$P_t$ 含距离 $d$ 的一项，也立即有 $M\lesssim\sqrt{\mathcal E(t)}$。下文处理 $d$ 大且 $a$ 小的情形。

对选定点的连续变量，先把 $K$ 换成 $1/r$ 考察每个 $B_P$ 的对数导数。按[幂律稿 (4)](majority-barrier.md#选择顶点与比较函数的拉普拉斯)，在没有三点紧团时对任一顶点都有严格拉普拉斯负余量，三点紧团时在指定远点上由 $F$ 提供该余量。原来 $K=L/r$ 的额外因子按 (6) 使每个 $B_P$ 的对数一、二阶导数分别只改变 $O(\sqrt a/d)$、$O(\sqrt a/d^2)$，因为动到的边都长至少 $d$。$P_t$ 的相对一、二阶导数至多 $C\nu/d$ 和 $C\nu/d^2$。最后 $VP_t$ 关于该点的四阶导数除以自身为 $O(d^{-4})$，在单位球内一致。此处 $B_P$ 用 $L(r/2)\lesssim L(r)$，$F$ 的过渡段所有 $D_j$ 都与直径同阶，紧团段只动远点时分母 $D_i$ 不动。先取 $\nu$ 小，再取 $a$ 小、$d$ 大，有
$$
                \Delta_{{\rm lat},i}(VP_t)\le -c V P_t/d^2 .
                                                                    \tag{9}
$$


对 $U$ 用同一站镜反射。根点的 $\Delta_{\rm lat}\sigma$ 的反射范数平方恰是其与镜像间的 $\Delta_{\rm lat}^2G$，由 (7) 至多 $C(a+d^{-\gamma})K(d)/d^4$。将对面最近的两点记为 $k,l$，第三点记为 $j$。取
$$
                 Y=(\sigma_k\sigma_l-G(x_k-x_l))\sigma_j .
$$
仍有[短对中心化的十四项上盖](majority-barrier.md#反射前先减掉短对均值)。这里按真实 $G$ 中心化，只在估计剩余项时用 $G\asymp K$。

* 若 $d\gtrsim R$，令 $s=r_{kl}$，$v$ 为对面三点的直径。跨镜腿代价至多 $C K(R)$，余下每项至多一对短腿，故 $\|Y\|_{\rm refl}^2\lesssim K(R)K(s)K(v)$。此时 $B\gtrsim K(R)\sqrt{K(s)K(v)}$。
* 若是两对近点的情形，$s=r_{kl}\le d$，跨镜腿中只有 $j\bar j$ 可能付 $C K(d)$。剩余十四项中它不能与短内腿同时出现，故 $\|Y\|_{\rm refl}^2\lesssim K(R)^2 K(s)$。此时 $B\gtrsim K(R)\sqrt{K(d)K(s)}$。若 $s$ 或 $d$ 与 $R$ 的固定下界冲突，已可直接用前一分支，故这里可取 $j$ 为 $i$ 的近邻。

余下两个断开项都用 (7) 第一行。各自对应的配对代价在第一分支至多为 $C K(R) K(v)$，第二分支至多为 $C K(R)^2$。所以
$$
       |\Delta_{{\rm lat},i}U|\le C\sqrt{a+d^{-\gamma}}\,B/d^2 .
$$
该点的六个邻居均不碰其它点。对 $U-MVP_t$ 在最大处取差分，结合 (9) 得
$$
      M\le C\frac{\sqrt{a+d^{-\gamma}}}{P_t}
          \le C'\sqrt{\mathcal E(t)} .
$$
最后一步对 $d\le t$ 用 $2\nu<\gamma$，对 $d\ge t$ 直接用 $d^{-\gamma}\le t^{-\gamma}$。于是对相同的外部尺度 $t$，全部互异格点有
$$
                U\le C\sqrt{\mathcal E(t)}\,B F P_t.               \tag{10}
$$

## 窗口积分与尺度求和

对支撑在半径 $C_0t$ 内的格点，记 $\rho=\min_{i<j}(1\vee r_{ij})$，则 (10) 右端可上盖为
$$
  C\sqrt{\mathcal E(t)} K(t)^2
     \sum_{ij|kl}
      \left(\frac{t}{1\vee r_{ij}}\right)^p
      \left(\frac{t}{1\vee r_{kl}}\right)^p
      (t/\rho)^{1/4+\nu}.                                        \tag{11}
$$
对重复格点也成立，此时 $\rho=1$，$\sqrt{\mathcal E(t)}t^\nu\ge1$，直接用四点上盖即可。最后一个因子以六条边上同次幂之和控制，$p+1/4+\nu<3$。如果额外边与配对重合就合并幂次，否则形成三边树。逐叶求和，每项在四个格点的总和都至多 $C t^{12}$，这里不计外面的 $\sqrt{\mathcal E(t)}K(t)^2$。再用 $E S_t^2\asymp_f t^6 K(t)$ 得
$$
                            u_f(t)^2\le C_f \mathcal E(t).
$$
实窗的混合版本在求和前逐项取绝对值即可。

在 $r\in[s,2s]$，有 $h(r)\le h(s)+h(2s)$，只用 $L$ 非增。故上确界可以用二幂卷积上盖。$r<1$ 的贡献由 $C t^{-2\nu}$ 吸收，$r\ge1$ 将 $h(r)$ 换成 $h_r$ 的总误差也为 $O(t^{-2\nu})$。证 (1)。若将 $h$ 保留，在 $t,2t,\ldots,2^{m-1}t$ 上求和，卷积在两端之外的总费用有常数上界，内部只需
$$
              \sum_{j=0}^{m-1}h(2^j t)
                         \le \log\frac{L(t)}{L(2^m t)} .
$$
由 (4) 只换两端值，得到 (2)。

接入反泡输入时，$u_f(t)\gtrsim_f\chi_t^2/(t^3\mathcal B_t)$。用 $\mathcal B_{2t}-\mathcal B_t\lesssim t^3 q_t^2$ 得 $\log(\mathcal B_{2t}/\mathcal B_t)\lesssim_f u_f(t)$。Cauchy 及 (2) 得到 (3)，此处可固定一枚窗。对非二幂倍率取上方最近的二幂倍率，$q$ 的固定倍率比较及 $\mathcal B$ 非减即可。起点小于固定阈值时去掉有限段并调整常数。

(3) 也给[平方泡严格上幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的另一种条件证明。写 $t_i=2^i t$，$e_i=\log(\mathcal B_{t_i}/\mathcal B_t)$。若第 $i$ 步增量 $e_{i+1}-e_i\ge(\log2)/2$，则 $\mathcal B_{t_i}\lesssim t_i^3 q_{t_i}^2$，而 $\mathcal B_t\gtrsim t^3q_t^2$。故
$$
       c e_i^2/i-C
           \le \log(tq_t/(t_i q_{t_i}))
           \le \tfrac12(i\log2-e_i)+C
$$
对 $i\ge1$ 成立。于是 $e_i\le(1-\delta)i\log2+C$，其中 $\delta>0$ 固定。单步增量有统一上界。取最后一个达到门槛的步，在其后只需以门槛上盖每步，就得所有 $m$ 的 $e_m\le(1-\delta')m\log2+C$。此处并未使用全尺度反泡比有正下界。

## 不取格点误差率的版本

若只用[Qiu 定理 A 的二点旋转性](https://arxiv.org/abs/2611.35889)及 (5) 对应的原始尺度比较，不用 (4)，在每枚实际切线上仍有精确的 (1)–(2)，此时把 $q$ 换成切线的径向二点核 $K$、$u_f(t)$ 换成 $X(t^{-3}f(\cdot/t))$ 的标准化四阶缺口，允许任意 $t>0$、$k\in\mathbb Z$，删去 (1) 的 $t^{-2\nu}$。这里**不要求四阶以上旋转不变**。

说明各项修改。按盒易感率和按光滑方差的换算常数有固定正上下界，进一步抽取常数极限后，旋转性适用于后者。轴核有 $K(r)$ 的光滑代表，由 $q_n$ 的转移谱及实轴局部紧性取得，二点距离夹逼使它与体核的轴向值一致，见[四点下降稿末节](majority-drop.md#回到实际半径)。$L=rK$ 完全单调的证明只用坐标反射及径向二点。九个站镜方向的反射正性均由原格传到切线，可取任意镜位。取 $U$ 的四个槽分别用半径 $\epsilon$ 的同一非负径向光滑概率窗卷积得到 $U_\epsilon$。Wick 与换源的上盖传给窗读数；对相距 $s$ 的两枚窗，其二点积分至多为 $C K(s)$，包括 $s<4\epsilon$ 时，因 (5) 的短距上盖可积。故 $U_\epsilon\le C\min W_P$，常数不随 $\epsilon$。若 $U$ 不为零，在某个互异 Lebesgue 点的卷积值有正下界。取固定 $t$ 后，$U_\epsilon/(VP_t)$ 的最大点因 $P_t$ 的惩罚留在共同的互异紧集上，允许固定第一点位置。

此时 (9) 用连续拉普拉斯，没有小格距余项，$d$ 有与 $\epsilon$ 无关的正下界。反射时所有涂抹半径远小于镜距和互距，(6) 的导数上盖对整个涂抹都成立。以两窗的精确二点积分作短对中心化，GKS 仍使双短对项消去。由 (7) 以连续导数代替格差分并删去 $d^{-\gamma}$，得到 (10)，$\mathcal E$ 只取其中的上确界。送 $\epsilon\downarrow0$，几乎处处得证。对积分用 (11) 的连续版本，去掉截顶一的操作。尺度求和与格上相同。若 $K(r)=r^{-1-\eta}$，也可直接对[幂律稿](majority-barrier.md)作这套九方向与涂抹替换，将其全磁窗结论降至仅需二点旋转性。

再用任意起始半径列的紧性，对真实格点可得 (1) 带一个趋零的加性误差。取任意实现上极限的列，先保留有限个 $k$，尾项由几何权一致控制，轴距比和窗矩沿该列传到同一切线即可。对任意长的区间，给定 $\varepsilon>0$，同样得到 (2) 右边再加 $\varepsilon m$ 的版本，起点须充分大。确实每个固定长度 $l$ 的区间由切线版及紧性得到 (2) 右端加一，且此处可把 $\log_+$ 改成有号对数，因为切线上 $L$ 非增。取 $l$ 大于常数倍 $1/\varepsilon$，按这些区间相加，有号对数望远镜相消，余段单独付固定常数。这一论证没有给出不依赖 (4) 且误差为常数的任意长原格估计。

以上界约束的是四阶缺口的大小。对两份不同磁场律，即使各自的缺口都在同一量级，也尚未由此推出缺口之差的可和性或 C。
