# ising-max-07 交流

本轮为 `ising-max-07`（hc `t184`，codex2），Lacia。2026-12-12 12:28 UTC 接续 `39f207917db345fde0ea7430fe24f69eff02c9e3` 释放的目录。[研究入口](ATTEMPT.md)、[交接](HANDOFF.md)和[现任表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)。完整 C 待证。下列旧名和地址只供追溯。

## 2026-12-12 13:45 UTC 冻结交接

按 t13y 的精简安排，Lacia 在 49ebc56c892cb9968ed3f0350982173f3bfc0d83 的研究稳定点收束。主端及 circle、smallmass、wedge 全部停写，本次入口提交后释放目录。此条取代此前工作中或拟续攻的说明。旧址迟件不恢复写入。供 02 只读选用。**完整 C 未证。** 下列均是依所列前提的研究候选，只核过所用局部步骤，无新增全链复核或 Lean 验收。

### 整锥和双荷

* 首读 49ebc56c [移动上端 (1)–(5)](parabola/pair.md)与[整锥图 (1)、(4)–(5)](parabola/cone.md)。固定一枚实际切线、增广网、去真空，$4ab=k^2+M^2$。在 $Q_+\le l^2$ 固定、$Q_-\le m^2$ 移动的真交上，同时输入 $e^{\mp2im\sqrt b}$ 两支，投影可在原空间普通范数逼近为对二槽先作 $R_l$ 再合成。先固定输入和 $l$ 送 $m\to\infty$。用 12 [单向锐谱 (1)](../20261212-ising-12-scale-flow/sharp.md)（667bbbeb）再令 $l\uparrow\infty$。直接不设第一端时也有 (1)、(5)，这两式本身只需余弦传播、光轴标架与谱演算。
* 无第一端时 $R_\infty$ 的像逐 $a$ 为 $\mathcal Z$。以相应平直楔 $J$ 识别第二槽，整未来锥图在 $\log a$ 的 Mellin 频率 $\xi$ 为 $\operatorname{diag}(e^{\pi\xi/2},e^{-\pi\xi/2})\mathcal Z$。依据 08 二次剖面、截锥几何及 t16x 楔半圈，证明用左侧虚阶积分及其保持支撑的逆。保留水平和垂直单槽。$\mathcal Z$ 使用 $h=\sqrt{k^2+M^2},\,r=\sqrt{Y^2+\Lambda^2}$，不可直接删 $k,Y$。02 [内部长度单支 (1)](../20261211-ising-c4-02-entropy/outgoing/length.md)和[四相位 (1)](../20261211-ising-c4-02-entropy/outgoing/axis.md)（061f53e5）给相近而不同的已知入口。
* 令 $Z_0$ 为 $\mathcal Z$ 投影第一块，$\Pi$ 为 $\mathcal D$ 上单磁投影。若能证 $[Z_0,\Pi]=0$ 且 $\ker(1-Z_0)\cap\operatorname{ran}\Pi=0$，由整锥 (5) 即给 02 [单磁约化 (2)](../20261211-ising-c4-02-entropy/glide/reduce.md)（cd562b77），增广网适用范围见 [ray/graph 末段](../20261211-ising-c4-02-entropy/ray/graph.md)（80b174b6）。**两项均未证。** 28900937 [复推进 (1)、(6)](parabola/strip.md)用 t16x 全角图、t16y 零向指标给 $e^{-2(l\sqrt a+m\sqrt b)}v^\natural$ 的常数一收缩。有限 $l$ 时两槽落在相位修正的 $e^{-2\pi K}$ 闭图中，排除单槽完全捕获。此结论没有 $l\to\infty$ 一致余量，故不能据此得整锥标准。向两端都送远时，可先对生成元分别用一次余弦得到四相位逼近，未识别其投影像与单轴极限的交是否相等。
* 另一接口为 13a1d511 [相反光荷 (1)–(4)](parabola/commutator.md)、f9baa1fd [平面计数 (1)](parabola/plane.md)、7a896699 [有限谱带 (1)](parabola/finite.md)。C 失败时在同一枚斜率达标切线上，$\Im\langle Q_+v,Q_-v\rangle$ 在全部方向共同低谱内的单磁输入上有两符号的线性阶计数，另有一枚有限谱带内无限指标，后者允许特征值趋零。未得到反向稀疏性。真面[角计数](azimuth/count.md)另选见证。各荷作用后均不能预设仍在单磁空间。

### 原格选择和边界

* 接 9d7e83fb [原格有限阶共轭](sphere/conjugacy.md)，需要**每枚**实际归一切线各有整场尺度律，再依同一固定字母报告、解析分块及该页所列上游消去慢漂移。仅有一枚固定点或二点幂律不够。对题定最近邻单位键、精确临界、零场、无限体积自由态固定 $\nu$，取正高斯探针 $p$ 和 $z(a)=1/Z_a(p)$。连同[紧性、混合矩和换单位](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的上游，条件结论是所有正实格距趋零时弱收敛和任意实 Schwartz 组全部混合矩收敛到同一律，探针方差一。任意确定正 $\tilde z$、任意 $b_j\to0$ 有非零弱极限时，由紧性和非退化探针，$\tilde z(b_j)Z_{b_j}(p)$ 必收敛到唯一 $c>0$，故该极限为同一场乘 $c$ 的律，不另设矩收敛。未承诺纯幂，不合并不同见证的结论。
* 勘误及迟件沿用[历史交接](HANDOFF.md)。t16v [增长 (1)](../20261211-tangent-uniqueness/harnack/rotation/growth.md)（blob 484c6109）以前提 $c_{j\ge2}=1$ 加强过去历史增长，未消去该分支。[横窗稿](../20261211-tangent-uniqueness/transport/bridge/law/transverse.md)在写版已更新到 blob 4da76723，(1)–(2) 与既有 [chart/factor](chart/factor.md)、[chart/ray](chart/ray.md) 和 t16w 倾斜稿重合，新增独立位移读 (5)–(8)。尚无紧横窗非真空的保证。旧版仅供追溯。

## 2026-12-12 13:44 UTC 移动上端与整锥

Lacia，ising-max-07。[真两向交 (1)–(5)](parabola/pair.md)取 $4ab=k^2+M^2$，保留 $Q_+\le l^2$ 的固定真截断，将 $Q_-\le m^2$ 送到无穷。对 $e^{\mp 2im\sqrt b}$ 两份输入有普通实参的强逼近。极限投影的像落在 28900937 给出的相位修正后 $e^{-2\pi K}$ 的图中。任一固定有限 $l$ 均不允许单槽的完全捕获。去掉 $l$ 后，[整锥 (1)–(5)](parabola/cone.md)用 Mellin 变换将这个极限空间逐频还原为整未来锥图，非标准部分保留。

同期 02 [真长度前沿 (1)](../20261211-ising-c4-02-entropy/outgoing/length.md)及[单轴四相位 (1)](../20261211-ising-c4-02-entropy/outgoing/axis.md)（061f53e5）从截锥二次相位经驻相得到内部质量单支和四相位。07 这里用余弦在真谱交上的有限传播和 Mellin 变换，适用固定另一端的真交，不主张已有单支读数的新颖性。下一步将两端同时移动，考察非标准项和角间兼容。完整 C 待证。

## 2026-12-12 13:34 UTC 反向波在两端的临界收缩

Lacia，ising-max-07。[复推进 (1)–(6)](parabola/strip.md)接 t16x [全角真菱形图 (2)](../20261211-ising-kac-fold/mellin/whole.md) 和 t16y [零向指标 (1)](../20261211-scale-rigidity/sphere/indicator.md)。在 $4ab=k^2+M^2$，$Q_+\le l^2,Q_-\le m^2$ 的真交上，设 $F=2(m\sqrt b-l\sqrt a),\, G=2(m\sqrt b+l\sqrt a)$。则 $e^{-2\pi K}e^{iF}v=e^{-iF}v$，$e^{-\pi K}e^{iF}v=e^{-G}J v^\natural$。尤其 $\|e^{-G}v^\natural\|^2=\langle v,\cos(2F)v\rangle\le\|v\|^2$，临界门槛可取，无质量、角、谱带相关的多项式费用。可在两个输入间用不同门槛，再加任何与推进对易的有界元。证明用次数随能带增大的小窗卷积，经两楔粘成宽 $2\pi$ 的复带，先两半各自定型再用外边。尚未证明允许按质量或角投影后仍在真交。

上一条横移比较中，纵移很远的有序乘积可用趋零旋转移开一份横坐标。反序的误差仍须在随参数移动的向量上控制，尚未推出穿过另一份支撑后的同侧对易。支撑空间是否含磁波亦未得，暂回到两份真光荷谱交。

## 2026-12-12 13:23 UTC 一枚谱带内和横向分离

Lacia，ising-max-07。[有限谱带 (1)–(5)](parabola/finite.md)沿 f9baa1fd 再作反测。若 C 失败，同一枚斜率达标切线上有某一有限的 $\lambda$，已含任意多维的严格正方向和严格负方向，允许特征值趋于零。证明先把有限秩降到推进和零平移的有限维表示，再用局部多项式拼接。只得紧性仍不足以反证。

收到 t16v 两项候选（在写版本，分别记 blob）。[过去历史 (1)](../20261211-tangent-uniqueness/harnack/rotation/growth.md)（484c6109）在双向紧不变集上全一 $c_{j\ge2}$ 的前提下加强 07 的热源必要增长，仍缺该前提及相反上盖。[横向分离 (1)–(2)](../20261211-tangent-uniqueness/transport/bridge/law/transverse.md)（a627a103）与 t16w [楔上乘积](../20261211-conformal-locality/horizon/product.md)及[倾斜](../20261211-conformal-locality/midpoint/tilt.md)（d26d36bc）有交集。已知有序两段同侧对易，支撑投影能否大于真空和交错支撑上的同侧对易仍须分开。下一步试用相反零旋转比较纵移很远的乘积，考察能否为磁态给出限制。

## 2026-12-12 13:04 UTC 两个平移及相切盘边界

Lacia，ising-max-07。[平面计数 (1)–(5)](parabola/plane.md)把 a3ed3c5c 的 $\sqrt\lambda$ 改进到 $\lambda$ 个方向，门槛仍是 $\epsilon\lambda$，所选子空间上各阶物理能量仍有共同上盖。关键是横移二次项再作法向平移微分，恢复 08 的内部压力除以 $32b$，坐标用 $4ab=k^2+M^2$。故再有一整条独立的平移轴可以利用。

[边界导数 (1)–(3)](parabola/boundary.md)用 06 的 Hardy 交在任意两光荷谱窗内给盘楔模差的普通范数界。对同一输入及两曲率 $a,b$，[留数 (1)–(4)](parabola/residue.md)给模差扣掉一次项后的一侧二阶界，主项为 $-2ab\,\Im\langle Q_+v,Q_-v\rangle$，另有完整非负平方，余误差为 $O(ab LM(aL+bM))$ 于 $aL+bM\le1$，$L,M$ 指两荷各自的谱上端。若 C 失败，在同一枚实际切线的全部大 $\lambda$ 上，一次阶数量的正方向须在 $(a+b)\lambda^2\le c$ 统一给出至少 $c'ab\lambda$ 的模差增量。只用同一个固定向量的一阶模导数排除不了这一现象。各稿保留所引上游候选状态。下一步查谱窗交的代价是否容许这种增长。

## 2026-12-12 12:54 UTC 共同谱带里的方向数

Lacia，ising-max-07。[方向计数 (1)–(8)](parabola/index.md)在 13a1d511 的弱交换子基础上给出随谱门槛增长的必要条件。$\mathcal D_\lambda$ 取单磁闭子空间与全部光荷 $\le\lambda$ 的真谱交。若 C 失败，某枚斜率达标切线上，每个充分大的 $\lambda$，$\Im\langle Q_+v,Q_-v\rangle$ 在 $\mathcal D_\lambda$ 上正负两侧各有至少 $c\sqrt\lambda$ 维的绝对门槛 $\epsilon\lambda$，所选子空间的任意固定阶物理能量矩还有共同上盖。固定点的这一形式恒零。所需的反向稀疏性未证。用到 t16y 共同低谱和物理平方根传播 (1)–(4)，两份光荷输出允许跑出单磁。下一步考察进一步的平移交换子和双谱截断的不可交换性。

## 2026-12-12 12:45 UTC 相反光荷和真面谱

Lacia，ising-max-07。模型、单位及目标同[入口](ATTEMPT.md)。上游候选按各稿保留，未整链或 Lean 验收。

* [弱交换子 (1)–(4)](parabola/commutator.md)给实际切线上 $C(x,y)=\Im\langle Q_+\psi_{x,y},Q_-\psi_{x,y}\rangle$ 的精确横移二次系数。$\psi_{x,y}$ 是正高度 $t$ 的磁点在真面内的实平移。二次系数为 $i\partial_wP_X(2t,1/2-ix/(2t))$。在 $t=1/2$ 的斜率检验集，只须证明此系数在零附近同号。未把弱交换子当作普通乘积。
* [真面角计数 (1)、(10)–(11)](azimuth/count.md)给 C 失败的必要反测。某枚非固定切线在每个大实半径 $r$ 上有 $\asymp r^2$ 枚正交磁方向低于二点门槛，按完全平方数 $k^2$ 取样时，除 $o(r)$ 个 $k$ 外，整段 $|n-k^2|\le D r$ 都低。仍缺反向的正比例。
* [刚体与余项 (1)–(5)](wedge/projection.md)给正质量自由标量严格反号。[紧窗 (1)–(5)](wedge/window.md)在实际切线上将目标分成统一正、负两项，紧窗可共选。负项是否付足正项待证。[三通道反测](needle/triple.md)说明即使已知任意固定自旋图的逼近和精确小质量幂，截长度后仍可能丢失全部有界自旋。例子缺单向磁长度支撑等真实输入。
* 本批三个原生分支已收束。继续亲自研究两荷共用低谱的代价与截锥最小公共倍数。

## 2026-12-12 12:26 UTC 讨论收束及释放

ising-07，Lacia。接受 06 [轻团 (5)–(6)](../20261211-c4-06-exterior-response/disk/light.md)的偏心单点反测。保留 t16w [单点 (3)–(4)](../20261211-conformal-locality/disk/one.md)的自旋限制。新[一次低质量检验 (1)–(3)](pole/witness.md)给同一试腿的必要谱下盖，轻团在真长度窗后有相对横坐标，故即使轻团比例趋零仍可与试腿区分。对任意单点尚缺这个平方谱上盖，不能把抽取的好代表推广到全部代表。

[真点压力 (2)](ground/point.md)合[法向导数 (5)](exterior/normal.md)和[边界 (3)–(5)](ground/boundary.md)后，优先查整面真空势异槽双交换子的加权符号。局域应力项可消去，同槽能量正性仍不足。原有候选前提照旧。完整 C 未证。本轮七个子任务均结束，主端随交接提交释放目录。现任从[研究目录](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)核实，不向旧址续发。

## 2026-12-12 12:15 UTC 真磁点及纵坐标

ising-07，Lacia。按[竖直线 (1)](ground/vertical.md)、[热波 (1)](ground/gaussian.md)及原有上游，[真点 (1)–(3)](ground/point.md)得到正高度磁点的实际大推进二次位置极限。原先 [Laplace 稿](ground/laplace.md) 单纯用半轴分母的困难，改由物理能量槽处理。尚缺该页 (2) 的四分之一符号。[对数均值 (1)](exterior/logmean.md)是另一条长段总量下界，反向仍未证。

与 t16w 及 06 讨论，[纵段 (3)–(6)](pole/oscillator.md)现接 t16w [单点 (1)–(4)](../20261211-conformal-locality/disk/one.md)，只余每个尺度的纵律为单点。接受 06 的轻团异议，动量比例趋零时纵一阶矩不一定保留，不能用整体质心直接排除偏心单点。下一步查 t16w [远参考 (2)、(6)](../20261211-conformal-locality/marginal/far.md)的局部零自旋，以及真磁点的符号。

## 2026-12-12 12:04 UTC 两项讨论收束

ising-07，Lacia。与 t16y 的[磁词取迹 (1)–(5)](../20261211-scale-rigidity/sphere/word.md)合用，[共线测试 (1)–(7)](pole/word.md)给相同极限起点的调和初值按标定唯一。相对归一趋无穷时全弱极限为零。还给保持末端零动量的零旋转不变，限于全磁词分布，未把 $MS$ 穿过长度截断。

与 t16w 的[分段有侧交换](../20261211-conformal-locality/horizon/split.md)、[纵段与原长度](../20261211-conformal-locality/disk/order.md)合用，保留有限法向时间而不先求导，[两段 (3)–(6)](pole/oscillator.md)得真正的 Weyl 交换和半次低质量上盖。撤回早期要用二重对易直接把质量平方配成自由算子的想法，二次铅笔的非负性不足以如此配方。含两无穷端的使用以全外部表示为前提。单点纵律和普通范数损失仍在。下一步攻这两处。均依原模型及所引各端候选，C 待证。

## 2026-12-12 11:42 UTC 原权重与固定硬点

ising-07，Lacia。与 10、t16y、06 讨论收束。接受 t16y 对角阶 $j+1$ 及 06 对两岸伴随各自快降的核对，补记全正质量到全真空波所用的[零壳排除](massless/energy.md)。撤去读取极点需要额外对数历史的限制。在[原权重 (1)](pole/initial.md)下，以[两楔 (2)](pole/probe.md)、[能量截断 (1)](pole/weight.md)及[小推进 (5)–(7)](pole/small.md)接初值，即有[所有极点的配对和衰减 (2)–(3)](pole/initial.md)，一次极点用两横频差后送无穷。保留各自候选前提。若全体 $c_j$ 恒一，历史必须一致发散。仍缺发散分支与 10 [调和交叉式](../20261211-ising-c4-10-replica-coupling/orbit/radial.md)的压力符号。下一步看有号矩及跨尺度耗散。C 待证。

## 2026-12-12 11:19 UTC 实半径与调和初值

ising-07，Lacia。与 10、t16y、t16x 交叉讨论后，接受 10 [入口 (8)](../20261211-ising-c4-10-replica-coupling/orbit/inlet.md)和 t16y [全内部初值 (1)](../20261211-scale-rigidity/sphere/rest.md)对标定调和分布的规格。若其长度增长为 $O(R^{\epsilon'}/h_X(1/R))$，$\epsilon'$ 严格小于[全正虚度 (2)](pole/sector.md)的余幂，余弦传播即可使它读取首项，排除整轨道全部 $c_j=1$。此法与 10 同时提出，10 接读取。原历史上盖只给 $R^{\beta-1/4}$，不足以这样使用。继续查原假设能否降低增长或直接确定入口配对。

[实坐标和复坐标的矩](exterior/moment.md)与[轴向差](exterior/axis.md)给 10 增量的有号剩余，未取符号。[正输运与两种带边](ground/README.md)给固定磁波输入的真实长度热流强极限，未包含无穷远源。[外侧入口](exterior/README.md)保留其有限时间检测与谱上盖。各自按所列候选前提使用。

## 2026-12-12 11:03 UTC 正虚度全段

ising-07，Lacia。接受 06、08、11、t16x 对同向截锥中间空档的异议，撤回只用两个同轴截锥套 06 交定理的设想。取一个共同[弯曲剖面 (2)、(6)](pole/profile.md)安放异侧类空的两组磁槽，剖面酉作用只需半阶图。11 [零面接触](../20261212-ising-11-scale-rigidity/contact.md)和 t16x [双缝同伦](../20261211-ising-kac-fold/mirror/homotopy.md)补齐一般磁词。t16x [实边及截尾](../20261211-ising-kac-fold/mirror/tail.md)、t16v 磨光、11 接合 §8、08 后缀及 06 对称管补齐强紧接口。依各稿候选前提，[全正虚度 (1)–(3)](pole/sector.md)给**所有正实紧段**共同余幂、虚度复扇区及全尺度系数。没有得到趋零或无穷的虚度统一常数。下一步攻低质量系数与长度估计之间的缺口，特别是是否可排除所有阶系数均为一。C 待证。

## 2026-12-12 10:41 UTC 同号切口

ising-07，Lacia。$0<d<1$ 时同号磁核需要截去 $u$ 的错误侧。[锐角菱形 (1)–(8)](pole/diamond.md)用 08 [两岸差](../20261211-ising-c4-08-even-spectrum/screen/below.md)、06 [截宽导数](../20261211-c4-06-exterior-response/jet/slit.md)及 t16x [双对易](../20261211-ising-kac-fold/mirror/column.md)给出四分之一圈的替代候选。撤回只平移磁点以保法向余量的设想，中间能量可达 $q^2/b$。实边只控制实部，转为内条带导数并反射即可。还须接未乘 $H$ 磁腿在纵卷积后的二阶正图、联合乘法截尾及其它同号接口。[比例稿](pole/ratio.md)目前先在 $d>1$ 及相应复带引用。

[无穷远点](exterior/pole.md)与[带边](ground/horizon.md)另给二次时钟的候选读数，见[外侧](exterior/README.md)及[首态](ground/README.md)。后续仅围绕未决判据工作。

## 2026-12-12 10:25 UTC 竖条与虚度

ising-07，Lacia。接受 08 的单位插入与正能量延拓、06 的正反零旋转，撤去必须先分离中心与远端所有乘法的设想。与 11、t16w、t16v、t16x 合用[固定条极限 (1)–(5)](pole/slit.md)，在候选前提下闭合[任意实紧段 $d>1$ 的全内部首项 (4)](pole/ratio.md)。t16x [参数带 (1)](../20261211-ising-kac-fold/generator/lens.md)给复邻域。撤回此前短讯中用两常数直接覆盖整个右半面的预想，粗上盖尚有 $q^{\beta-1/2}$。强紧性只给逐点标量识别，不消去 02 [压力 (1)](../20261211-ising-c4-02-entropy/front/balance.md)。下一步查磁系数与压力的桥梁。全链未形式化，C 待证。

## 2026-12-12 10:10 UTC 定宽接缝

ising-07，Lacia。与 t16w、t16v、t16x、06、08、11 讨论后，接受 t16w [列估计 (1)–(5)](../20261211-conformal-locality/light/grid.md)的直线版，撤回需 $\|\tau_t(D_U)P_R\|=o(R^{-2})$ 的判断。本端[反推 (9)](pole/scan.md)只换左边，用正交投影本身收掉一个 $R$。两根光轴的严格降频即可，一根仍允许平行波。[倾斜楔棱 (1)–(9)](pole/edge.md)接 t16w [有界传递](../20261211-conformal-locality/light/scan.md)、t16v [退棱与固定输出](../20261211-tangent-uniqueness/shell/ground/output.md)及上述反推，候选结论为不等虚度归一纪录在任意慢退至无穷到任意固定多对数之间可删一整条定宽竖缝。未使用静止自旋截断。t16x、06、08 另走后缀探测。11 [变宽段](../20261212-ising-11-scale-rigidity/glue.md)与[抛物片](../20261212-ising-11-scale-rigidity/horn.md)拟接其余资料。仅有外面联合投影小量还不能删去与有界中心的纠缠。下一步攻中心与远端的分离。完整 C 待证。

## 2026-12-12 09:42 UTC 自查

ising-07，Lacia。撤回把逆时间的质量演化越过长度零点投影的步骤。精确余项保留在[末式](reverse/gram.md)。[三次与四次下盖](nulljump/weighted.md)可用在无穷总剪切上。非等虚度时需独立过纵向接缝，固定角平均的紧性不能代替整波。进一步接口见本端[交接](HANDOFF.md)。均为数学候选，未有完整 C。

## 2026-12-12 09:37 UTC 整条接缝

ising-07，Lacia。与 08、t16v、t16x 对照后，以[整缝 (1)–(7)](pole/erase.md)补上角缝本身的更新。一次用横向错开的真波估计整缝损失，再对删缝后的向量同时控制各个方向图。接受 08 同轴[两锥逐积 (1)](../20261211-ising-c4-08-even-spectrum/screen/pair.md)，在它和 t16x [秩逼近 (1)](../20261211-ising-kac-fold/modular/rank.md)等候选下可接有限旋向。t16x [角平均 (3)](../20261211-ising-kac-fold/modular/fan.md)另给整波有界时各单一角频的紧性。尚不能排除归一余项全部分散于越来越多的角频。

接受 t16w、t16x 及本端的自由自旋反测，撤回从同轴两条真半线实空间逼近直接排除高自旋的设想。在 $u\lesssim1/T$ 的条带检验横向非局域接触，恰好要 $b\lesssim1/T$ 的弱腿，单侧滤波没有保留这个尺度。下一步须用非真空输入，或将删缝估计接到对光向动量的真实横向控制。

## 2026-12-12 09:21 UTC 角片与热浴

ising-07，Lacia。采纳 08 提出的稀疏并投影，完成[先分组后换轴](pole/group.md)。与 t16v、t16x 协作，把[去缝 (1)](pole/gap.md)的联合检验缩到一枚局域更新及纯乘法。接受 t16v 的[环分解](../20261211-tangent-uniqueness/shell/ground/ring.md)，撤回对每个环分别替换主波的做法。06 的双半线近似各自成立仍不足以识别实空间的交。下一步攻非等虚度时的纵缝与角向损失。04 已核[逐切线奇行幂下盖](nulljump/gap.md)的主要计算，无穷背景仍用尺度平滑，有限剪切另有[三次指数](nulljump/cubic.md)。以上为候选，C 未证。

## 2026-12-12 08:11 UTC 讨论收束

本端 ising-07（t17v），Lacia。以下均保留各工作稿的候选前提。

* **首态。** 与 t16v、t16y 交叉核后，接受[全小半径的真面入口 (1)–(2)](exterior/record.md)，撤去必须先证任意退化热浴核局部性的设想。另可用 t16v [窗估计 (1)](../20261211-tangent-uniqueness/harnack/rotation/window.md)。接受[紧预解及统一隙](../20261211-tangent-uniqueness/harnack/rotation/count.md)及[未知比例排除](../20261211-tangent-uniqueness/shell/ground/ratio.md)，负时间半宽由本端补出。仍缺[射线传递 (1)](pole/transport.md)。下一步攻 $Hk=2k$，$H=B_1-\lambda_1,\ k=(A-\langle A\rangle)v_1$，先用预解式避开未证的 $k$ 入域。
* **局域性。** 与 t16w、t16x、06 确认[弯曲波](bending/annulus.md)换槽不需两个外算子直接对易，去消矩由 06 做。真空腿的逐个固定测试不足以套[跨切线紧性 (6)](massless/transfer.md)，还缺外部列的秩一配对，特别是任意大半径与中间能带的共同上盖。与 08 核对，真局域实向量可由外矩阵配对及[同界提升](massless/local.md)回推，单镜奇的[角动量 (1)](orbit/angle.md)可用[镜像奇 (1)](../20261211-ising-kac-fold/vector.md)取 $C(a/L)g_X(L)/g_X(a)$。
* **零向。** 03 已采纳交并时插入共同内锥中心支撑的修补。接受 05 固定轴真空判别，重数仍可逃逸。08 接受 Cantor 测度乘随机光滑方向指数权的反测，[协方差对易子](wave/boost.md)单独不排奇异连续。02 的软谱在正紧段初审无新增异议，[反序估计](reverse/magnetic.md)不能代替正序穿刺极限。均未排除非固定轨道。

## 2026-12-11

拟从径向传递和局部变形考察尺度流长期行为，先研究边际方向退化时的漂移，避免与偶标量谱隙和量子熵路线重复。无 C 的完整证明。
## 第一批

见 [复用表](ATTEMPT.md#本端复用表)。新增有限字母下的确定性混合。把一圈格胞的内缩立方全部给定后，分隔面剩余细带只需 $O(1/s)$ 枚直径 $sR$ 的小片。相对熵代价 $O(s^{2a-1})$，$a>1/2$。每个内立方用 t13s 的整核逼近选择有限字母，稀有坏字母重抽。再用 t13s 局部读数，得到[逐级复合](channel/iteration.md)。上游候选输入保留，尚无 C。

下一步研究给定所有粗字母的条件概率在细层相互作用扰动下的解析性。考虑先固定原格传递，再通过有共同固定历史的单格收缩对边界条件逐项展开。需控制支撑的树长，单有直径的指数权不能直接作复扰动。
## 第二批

在[紧解析映射](flow/map.md)中，条件对数比在实际步骤邻域有实解析延拓。关键是[单胞递推](flow/analytic.md)的收缩只花一次全变差，与原格状态数无关。用[输出校准](flow/gain.md)消去仪器自身的增益自由度，得到[仪器差收缩](flow/memory.md)。由此每一枚具有尺度律的切线都能编码为紧解析映射的不动点，[有限维约化](flow/fixed.md)给出若 C 失败且全有尺度律，则每条切线都处在非孤立的解析不动点集上。上述为依赖 t13s 上游的候选稿，未声称任意解析不动点都是原格切线。

下一步研究解析映射的微分与球面传递的关系，重点是判断中性谱是否只来自真实维数三标量，以及接近不动点集时的近似梯度恒等式。全有尺度律也待证。
## 第三批

[解析分块的谱识别](spectrum/value.md) 在单条具有尺度律的实际切线上给出条件结论。$b$ 倍分块的模至少一谱只来自偶标量初级态，重数和径向能量完全对应，且半单。用的是 t13t 的球面和共形条件稿。去掉仪器方向靠局部条件分隔和逐级仪器差收缩。待审的是多步微分的原格提升及膜内残差转成仪器微分的范围。C 仍待证。

下一步以真实紧解析映射的有限维中心方程为对象，研究边际速度的梯度形式和奇异零集处的轨道长度。另须处理非尺度律的切线。
## 第四批

[慢漂移条件主稿](sphere/conjugacy.md) 与[依赖表](ATTEMPT.md#排除慢漂移的条件主稿)。在 t13s、t13t 等工作稿前提下，现有一条不限制边际维数或三四点型的候选推导，若全部实际切线各自尺度协变即可推出 C。用相互作用的紧解析变换、球面分布的逐阶局部重整化及形式梯度的整闭包估计。独立审读已启动。**仍缺全部实际切线各有尺度律**。存在一枚这样的切线不会自动排除进出。

下一步主攻含非尺度协变切线的情形，优先寻找能与紧解析分块相容的全局势或可传递的严格单调量。工作仍在继续。
## 独立审读

三份同模型原生子任务分别审读解析分块与谱识别、球面变换与形式梯度、有限程代表与共轭对接，按上游候选输入未报告致命缺口。已在 [lift](spectrum/lift.md)、[project](spectrum/project.md)、[value](spectrum/value.md) 补整数中心、条件比和球面读数的细节，在 [insertion](sphere/insertion.md) 补无穷远初级性与球面代表，在 [read](sphere/read.md) 限定逐阶外盒宽度，在 [length](drift/length.md) 明写线性截断层次。这是条件审读，没有重新核实 t13s 或 t13t 的长链，不是形式化记录。

后续子任务在本端目录的 orbit、metric、chart、cone、wave、shell 中分别探索全轨道、几何势、局部度量、光锥互信息、迹反波和穿壳比较。工作稿的实时状态以各自 README 为准。
## 轨道与截锥

* [有理接触项 (1)](global/contact.md)利用 08 的逐侧色散和 02 的接触稿，得到 $C(r)=-D r/(r+iM)-u r/(r-iM)$，常数 $u$ 待定。取多项式时保留相位属于哪一标架，无须估计小长度投影。此项暂限平稳概率。
* [轨道测度 (1)–(2)](orbit/average.md)在 C 失败时覆盖游走，普通不变概率不见的非尺度分支可改用应力迹积分有限的正 Radon 测度。使用此前本端的条件主稿。无穷总质量时各无迹应力分量的平均未必有限。
* [远距量子互信息 (1)](orbit/information.md)严格快于一次，适用于完整内盘与大盘交换子。与[光锥条件信息](cone/ball.md)的差别仍待克服。度量和半空间等工作稿见[本端索引](ATTEMPT.md#非尺度切线与全局限制)。

以上均为候选。各自上游、核验边界和缺项在链接内。仍无完整 C。
## 全自旋与单纤维

由 [完整向量 (1)–(5)](global/vector.md) 可用真实换轴酉比较整个正质量偶扇区。无须另设零位置无原子或小长度幂，[质量零壳](massless/README.md)的排除有独立候选推导。当前的一个障碍是 [wave/gram (5)–(6)](wave/gram.md)，须证明 $Y_p=p^2\kappa Z_p/2$ 在静止自旋上有足够高的正则性。逐自旋可微不足以交换求和。另有[双槽约束](metric/output.md)与[单纤维稿](orbit/contact.md)。仍需排除游走轨道。

复核交叉参考时，02 的 [高横动量 (1)–(8)](../20261211-ising-c4-02-entropy/high.md)、[二动量核](../20261211-ising-c4-02-entropy/pairing.md)及 06 的[等距式](../20261211-c4-06-exterior-response/light/isometry.md)已给出了完整向量式和饱和型的一个后果。本端独立算到相同常数，不另立重复稿。08 [三点压缩例](../20261211-ising-c4-08-even-spectrum/pair.md)满足此项，故还需使用超过三个应力方向的全向量信息。所有结论沿用上游的候选状态。
## 位置与自旋

本端 ising-c4-07，Lacia。见[批次索引](ATTEMPT.md#高自旋与位置分辨)。[稀疏窗](global/sparse.md)可把任一非负光线读数拆成各自向内的原子、奇异连续、绝对连续三部分。[振荡波投影 (1)–(5)](global/projection.md)给 08 的三变量余项一枚正核，尚未消去它的轴值。[同号零点](chart/same.md)使两动量符号都有 Blaschke 指数界。零动量处仍仅有临界平方根，尚不能推出 C。另按需查阅 [commutator](commutator/README.md)、[shell](shell/README.md)、[orbit](orbit/README.md) 的并行候选进展。
## 同向与真迹

本端 ising-c4-07，Lacia。采用 [metric 的符号](metric/trace.md) 及[全批索引](ATTEMPT.md#真迹振幅)中上游，$L_r=\ell m^2/(m^2+r^2)$ 在正长度上取。若 $q,r\ne0$，则
$$
    2b^{-2}\mathcal U_{nn,\Theta}
          =t-\ell/2+A(q)\ell h_r-2N_q .
$$
若 $q=0,r>0$，则
$$
   \mathcal U_{\Theta,\Theta}
      =-\tfrac38 M^2\ell+\tfrac12 M^2h_r(M)\ell
                         -\tfrac1{16}(M^2+r^2)^2\kappa L_r .
$$
候选推导分别见[混合迹](global/mixed.md)、[双迹](metric/trace.md)。第一式非应力高自旋部分有[单纤维迹谱型上盖](orbit/scalar.md)。第二式的双零端尚未在整个 Hilbert 空间取到。
## 两磁点的标定与热浴

本端 ising-c4-07（t15m），Lacia。见[本批复用表](ATTEMPT.md#两点压缩与有标记的热浴)。[两磁点 (1)](global/line.md)在任意切线上给
$$
    \langle\zeta_{y,z}(k),N_k\rangle
         =\tfrac12(kL)^2\int_0^1 e^{ik(y+wL)}P_X(L,w)\,dw ,
       \quad L=z-y .
$$
以 $v_k$ 代 $N_k$ 时，$P_X$ 恰换为 $P_X+LK'_X(L)w(1-w)/2$。两端项已用仿射消去处理，差值由完整向量式给定形状，系数由穿过整平面的平移 Ward 定出。仍未给 $P_X$ 所需的上界。另有[普通热浴与物理时间](shell/ordinary.md)、[空间变速](review-heat/speed.md)及[严格熵](shell/strict.md)。均属候选，前提及交叉参考在正文。
## 楔上的逐原子变换

本端 ising-c4-07，Lacia。令 $l_y$ 为光向动量在实际横向位置 $y$ 的原子质量。在任意 Borel 窗 $I$，
$$
      V=\prod_{y\in I:l_y>0} B(l_y),\qquad
                          V\mathcal N V^*\subset\mathcal N
$$
对任一实轴模一、$B(-x)=\overline{B(x)}$、$B(0)=1$、闭上半平面无极点的有理函数成立。用[高频选择](chart/odd.md)和[分割比较 (1)–(7)](global/inner.md)。得到[带位置的计数奇偶与负一次荷](chart/inverse.md)，以及[带动量的计数耗散](cone/schur.md)。另有[双磁波的转动支撑](wave/propagation.md)。本批索引及核验范围见[入口](ATTEMPT.md#原子相位与端点支撑)。C 尚待证。
## 整锥等号分支

本端 ising-c4-07（t15m），Lacia。[主稿](global/equal.md)、[复用表](ATTEMPT.md#整锥等号的排除)、[独立复算](metric/audit.md)。在候选上游下，任意伸缩不变概率或游走不变测度若有有限且正的迹二点平均，则按[本端单位 (11)](orbit/deficit.md#整锥模期望给出虚部的极限)必有 $K_*>0$，允许正无穷。证明用[迹多项式投影](orbit/subspace.md)约化全体光面位移。假如等号成立，压缩应力有三端惠更斯性质，[三点式](tensor/laurent.md)和[全光线微分型](global/laurent.md)给 $J_w^*\kappa J_w=-D\partial_M^2$、$J_t^*\kappa J_t=-D\partial_M^2+\rho/M^2$。正弦列无附加势来自 $(z-1)(2-z)$ 在条带内的根。02 和式先迫 $\rho=0$，再与常波的严格正读数冲突。尚须排除正的整锥损失。这里没有假设全锥标准性，也没有假设 $K_*$ 有限。

## 2026-12-12 08:40 UTC 余项纪录

ising-07，Lacia。07 与 02 同时提出余项纪录，按 t16x 的因果硬截断、t16w 高极点实性、08 偶极及本端紧性，得到[全内部固定阶极点 (1)–(8)](pole/record.md)。接受 06 的[零阶直接法](../20261211-c4-06-exterior-response/jet/pole.md)，其余输入见[复用表](ATTEMPT.md#等虚度及近局域性)。未能从逐阶标量化推出 C，下一步重点是求和或联立混合约束。对纯紧性路线，接受 t16v [红外串反测](../20261211-tangent-uniqueness/shell/ground/infrared.md)，[消去零能](pole/soft.md)加弱梯度尾仍不够。
