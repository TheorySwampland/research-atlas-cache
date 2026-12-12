# 从双频上谱恢复有序磁词的截锥实性

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线，使用增广网。采用[双频预算 (1)、(3)–(5)](twovariable.md)、[小盘谱上端 (1)–(2)](triangle.md)、t16y [共同谱带 (1)](../../20261211-scale-rigidity/traceprobe/band.md)、[实群换元 (5)](../../20261211-scale-rigidity/traceprobe/tube.md#一组共同光滑向量)及各自候选前提。这里先得到整份标准实空间的包含测试，不将单侧低谱稠密性作为前提。

## 右连续层与结论

以 $u=t-x,\ v=t+x$ 为光坐标，$y$ 为横坐标。$W=\{u<0<v\}$，$Q=Q_+$，$Q_-$ 为相反光荷，$B$ 为 $W$ 的推进生成元，$J_W$ 为楔模共轭。$\mathscr B$ 是在全部方向上有同一个有限上谱界的向量的线性空间，界可依向量而定。定义非负自伴算子 $\widetilde Q$ 的谱族

$$
        E_{\widetilde Q\le l}\mathcal H
          =\bigcap_{\epsilon>0}
                   \overline{\mathscr B\cap
                                E_{Q\le l+\epsilon}\mathcal H}
                                         \qquad(l\ge0).
$$

取任意 $d>0$。令 $f$ 为实光滑紧支测试，支在
$$
          0<-u_1<\cdots<-u_m<1/d,\qquad
          0<v_1<\cdots<v_m .
$$
记 $\nu\in\mathbb N_0^m$ 为任意多重指标。用 $\mathfrak X$ 表按所列顺序的磁场词的真空波，则

$$
 \boxed{\quad
      x_f=\int f(u,v)
          \left.\partial_y^\nu
            \mathfrak X((u_j,v_j,y_j)_{1\le j\le m})\right|_{y=0}
                                       du\,dv
                   \ \in\ e^{id\widetilde Q}K(W).
      \quad}                                                        \tag{1}
$$

$K(W)$ 是真空 Tomita 标准实空间，$m$ 为任意正整数。上述磁词支在 $C_{n,d}=W_d^+$，各点两两严格类空。真实横向零宽的读法用双频预算稿的差坐标谱估计和横向磨光；尤其允许各个横向导数阶数任意大，只须先固定该多重指标。

## 实结构和换元

所给层递增且右连续。它在无穷端穷尽全空间，因为每个 $\mathscr B$ 内向量在某个有限层内，且这族向量稠密。左端补上负半轴的零投影即得谱族。显然
$E_{\widetilde Q\le l}\mathcal H\subset E_{Q\le l}\mathcal H$。由[两方向已经足够](triangle.md#结论)，$\mathscr B$ 也等于 $Q_+,Q_-$ 各自有有限上界的向量空间。两份荷分别由推进按相反倍率缩放，$J_W$ 保持这两份荷。后一项对 $Q_+$ 用半侧包含，对 $Q_-$ 用对楔的同一关系和 $J_{W'}=J_W$。故 $\mathscr B$ 在推进和楔共轭下不变。直接搬运谱族得到

$$
       e^{itB}\widetilde Qe^{-itB}=e^t\widetilde Q,\qquad
                 J_W\widetilde Q J_W=\widetilde Q .
                                                                    \tag{2}
$$

此处没有假设 $Q$ 的各个谱投影保持 $\mathscr B$。

## 提出恢复后的单侧因子

将上节输入按 $u_j\mapsto-u_j$ 换元，选 $U<1/d$、$V<\infty$ 包住两组正坐标。取[双频稿](twovariable.md#多磁管与双频结论) 的 $F(z_1,z_2),W(z_1,z_2),h(z)$。这里 $W$ 带两个自变量时只指阻尼波。$x_f=F(1,-1)$。对上半面 $w$，置
$$
         X(w)=F(w,-1/w)=e^{i\log w\,B}x_f .
$$
真空波在实正边的推进公式延拓到内点，见双频稿 (4)。上半面范数至多 $M=\|x_f\|$，因为两两严格类空，反向词等于原词，故 $S_W x_f=x_f$。严格说先把横向导数窗磨开并把各标签分到紧支小盒，支撑仍两两类空，实性由从属代数及反序词，最后强收敛。因而 $X(w)$ 在两实半轴连续，且 $X(-1)=e^{-\pi B}x_f=J_W x_f$。

由双频稿 (1) 和本页谱族定义，几乎处处
$$
                 \widehat W(s_1,s_2)
                    \in E_{\widetilde Q\le U s_1}\mathcal H .
$$
确实每个频率对的向量已经同时有两方向的有限上界。第二份预算的大小可以任意大，只须在该频率对有限。

记 $P_j=E_{\widetilde Q\le j}$。双 Fourier 的 Hardy 内点反演给出

$$
 \begin{aligned}
   H_j(w)&=e^{-idw\widetilde Q}P_j X(w)\\
     &=\frac{1}{2\pi h(w)h(-1/w)}
         \int_0^\infty\!\!\int_0^\infty
           e^{iw(s_1-d\widetilde Q)-is_2/w}
                   P_j\widehat W(s_1,s_2)\,ds_1ds_2 .
 \end{aligned}                                                       \tag{3}
$$

第一频率只花 $dU s_1<s_1$，第二份指数的模至多一。更精确地，积分中波范数至多
$$
       e^{-(1-dU)s_1\Im w-s_2\Im(-1/w)}
                                      \|\widehat W(s_1,s_2)\| .
$$
所以是绝对二次配对，Cauchy 给
$\|H_j(w)\|\le C|h(w)h(-1/w)|^{-1}|w|/\Im w$。
在 $\Im w\ge1$ 上这个界至多为 $1+|w|$ 的固定幂乘常数，因 $|w|\ge1$。在 $0<\Im w\le1$ 上先用 $e^{dj}M$。于是对每个固定 $j$ 有闭半面的多项式上盖，边界除 $w=0$ 外至多 $M$。乘 $(1-i\epsilon w)^{-N'}$，$N'$ 充分大，在大半圆用最大模再送 $\epsilon\downarrow0$，得 $\|H_j(w)\|\le M$。零点用小弧上界 $e^{dj|w|}M$ 即可。去掉 $j$ 后得到

$$
    \boxed{\quad H(w)=e^{-idw\widetilde Q}e^{i\log w B}x_f
                   \text{ 在开上半面全纯，}\qquad
                       \|H(w)\|\le\|x_f\| .\quad}                  \tag{4}
$$

全纯性由紧谱配对和共同界。实轴非零点弱边值由同一配对识别，范数等于 $\|x_f\|$，故强连续至边界。

## 两端的 Tomita 关系

置 $\xi=e^{-id\widetilde Q}x_f$。按 (2) 在正实边
$H(w)=e^{i\log w B}\xi$。因此 $H(e^z)$ 是实推进轨道在 $0<\Im z<\pi$ 的有界全纯延拓，连续至上沿。用 $B$ 紧谱测试配对再用边值唯一性，得 $\xi\in\operatorname{Dom}e^{-\pi B}$ 且
$$
        e^{-\pi B}\xi=H(-1)
                 =e^{id\widetilde Q}J_W x_f
                 =J_W e^{-id\widetilde Q}x_f=J_W\xi .
$$
最后一步利用反酉性。故 $S_W\xi=\xi$，即 (1)。

**范围。** 只用了每一双频处的两轴上谱、上半面曲线恢复、真实类空词的横向导数及楔实性。未将这些有序词的实闭张成当作全部截锥实空间，亦未由单个上谱有限直接令 $\widetilde Q=Q$。
