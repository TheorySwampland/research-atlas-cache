# 同心两尺度正窗的首根分裂比可按幂分开

本端 `ising-c4-01`。条件推导。两尺度读数都用光滑非负非零紧支窗，对每个坐标分别偶，在每个正半轴上非增。下称对称窗。与[远移换序](switch.md)相比，构造试验窗时**两部分在同一个中心**，故仍可用[镜面运动公式](../motion/mirror.md)。只在测分裂时才另用一份远移副本。单向结论只用两枚不同的相邻切线。双向同窗结论还用 [c4-07 强版测度][avg]及[本端根的速度][root]。全部输入均作候选，**原格上相应的排除估计仍待证**。

## 结论

固定原格与[换序稿](switch.md)的 $F_R$，$f_r(x)=r^{-3} f(x/r)$。记
$$
    D_R(w,d)=\frac{F_R(w+\tau_d w)}{F_R(w)}-1,\qquad
    B_R(w,d)=\frac{D_{\lambda R}(w,d)}{D_R(w,d)} .
$$
$\tau_d$ 指沿第一轴平移 $d$。任选一枚固定对称窗 $\psi$。若 Comparator C 失败，则有真闭子群 $E\subsetneq\mathbb R$，对每个 $\lambda>1,\ \log\lambda\notin E$，有两枚固定的对称窗 $f_1,f_2$、常数 $c>0,\ P<\infty$，对每个充分大的实数 $r$，可从两枚中选出一枚 $f$ 并选实数 $q_r>0$，使
$$
        w_r=f+q_r\psi_r,\qquad
        M_r=c\,r^\alpha (1+\log r)^{-P},\qquad \alpha>1/2 ,
$$
满足
$$
      \boxed{\qquad
          \liminf_{R\to\infty} B_R(w_r,d)\le M_r^{-1},
              \qquad
          \limsup_{R\to\infty} B_R(w_r,d)\ge M_r
       \qquad\text{对所有充分大的 }d .
       \qquad}                                                      \tag{1}
$$
$\alpha$ 为[滑动幂][power]的下指数。$q_r$ 可取有理，并有 $c' r^\alpha\le q_r\le C' r^\beta$，$\beta<3/4$。$d$ 的下限及实现两向结论的两列 $R$ 可随 $r$ 变化；这两列可对相同 $r$ 的所有大 $d$ 共同使用。允许只看整数 $R$。若使用较小的任意固定 $\alpha'\in(1/2,\alpha)$，可将 $M_r$ 简写为 $r^{\alpha'}$。

**单向版。** 只要有一枚实际切线 $X$ 在倍率 $\lambda$ 下不动性失败，就有两枚固定对称窗和 $c>0$，对每个充分大 $r$ 都能取上述 $f,q_r$，使 (1) 的一侧以 $M_r=c r^\alpha$ 成立。方向可依赖 $r$，固定实现 $X$ 的列即可。此项不使用 [c4-07][avg] 的任何动力学输入。若全体切线各自有尺度律时用其[局部消漂候选][drift]，则 C 失败时至少在二、三倍之一适用该项。

## 对称窗的首根比能识别全律

记 $\mathcal K$ 为实际切线紧集，任意两枚场单位可以分别任取。若 $F_X(f)=c F_Y(f)$ 对一切对称窗成立，先取一枚光滑紧支非负、各坐标分别偶的 $g$，不要求单调。选径向光滑隆起 $\phi$，其支撑内含 $g$ 的支撑，且在后者上 $-\partial_j\phi/x_j$ 有正下界，$x_j=0$ 按连续延拓读取。可取足够大球上的 $\exp(-1/(1-|x|^2/a^2))$ 内部，外侧为零。由于 $\partial_jg/x_j$ 有界，$\phi+t g$ 对小 $t>0$ 仍为对称窗。由[单根定理][simple]和有限维整解析，$F_X(\phi+t g)=c F_Y(\phi+t g)$ 延拓至所有 $t>0$。重定标送 $t\to\infty$ 即得 $g$ 上相等至比例。

对于一般光滑紧支非负非零 $g$，将 $g$ 平移至远处 $(L,L,L)$，再加上各坐标独立反射的八份镜像，含未反射的一份在内共八份。这张窗逐坐标偶。由[远隔解耦的用法](../gauge/cone.md#远隔副本)，极限为八份独立同律之和，场的反射对称保证各份同律。特征函数在复紧集一致收敛，李–杨实根性和复根传递给首根倒数趋于原 $F_X(g)$，重根不影响。故所有这类 $g$ 上均同一比例，由[首根识别][zero]得到全律至单位。相同推理表明只用可数稠密对称窗也够。

下面记 $\tau=\log\lambda$，$T=\sigma_\tau$ 为归一伸缩，$S_t X=X(e^t\,\cdot)$ 表不重取单位的伸缩。置
$$
    a_f(X)=\log\frac{F_X(f)}{F_{S_\tau X}(f)},\quad
    \rho_{f,r}(X)=\log\frac{F_X(f)}{F_X(\psi_r)},\quad
    \Delta H=H\circ T-H .
$$
则
$$
             \Delta\rho_{f,r}
                    =a_\psi\circ\sigma_{\log r}-a_f .               \tag{2}
$$
两边在 $\mathcal K$ 上的上确界范数由固定 $f,\psi,\lambda$ 控制，与 $r$ 无关。若 $TX\ne X$，上述识别给两枚对称窗 $f_1,f_2$ 使 $a_{f_1}(X)\ne a_{f_2}(X)$。因此任意 $r$ 下至少一项 $|\Delta\rho_{f_j,r}(X)|$ 有共同严格正下界。用这两次读数的中点作阈值 $\log q_r$，便得单向版需要的首根换序。先说明怎样得到**同一阈值的两向**换序，再给两版共同用的场估计。

## 双向换序的代价只随对数距离增长

假设 C 失败。若有伸缩不变概率给非尺度协变部分正质量，将该概率记为 $\mu$，例外群取使 $\sigma_t X=X$ 对 $\mu$ 几乎处处成立的 $t$。否则取 $E=\{0\}$，以 [c4-07 不变测度稿 (1)–(2)、(6)][avg] 的强版构造取 $\mu$，支在非尺度协变开集上。这时每个 $\tau>0$ 都满足[单倍率输入 (P)][trace]。两种情形对适用倍率均有 $TX\ne X$ 的正测度集。

使用固定 $0<p<1$，概率情形可任取，无穷测度情形取[不变测度稿][avg]的指数。对每枚固定 $f$ 有
$$
 \begin{aligned}
  &\int|\Delta\rho_{f,r}|\,d\mu<\infty,\qquad
     \int \Delta(H\circ\rho_{f,r})\,d\mu=0
                          &&\text{对任意实 Lipschitz 函数 }H,\\
  &\int|\Delta\rho_{f,r}|^p\,d\mu\le C_{f,\psi,\lambda}(1+\log r)
                          &&(r\ge1).
 \end{aligned}                                                       \tag{3}
$$
第一行只需每次固定 $r$。由[根的速度 (1)][root]先对光滑 $H$ 传递，再用同 Lipschitz 常数的光滑磨光和可积上盖。概率情形两行均直接。

在无穷测度情形，核对第二行的强度。取[不变测度稿 (3)–(6)][avg]构造中固定的时间步 $u=\log b$、分离测试表和权 $D$。由构造，$\int D^p\,d\mu_0<\infty$，而 $\mu$ 是将 $\mu_0$ 沿 $[0,u]$ 平均后乘正常数。用同一步 $u$ 的[单倍率表][trace]和[平衡稿 (3)](../gauge/balance.md)，权 $D$ 中指数衰减率可取充分小，使平衡稿所取的 $H_0(X)$ 由 $C D(X)$ 上盖。必要时先增大有限测试表，这仍符合原构造。对固定有限组根比的光滑函数 $G$，由[根稿 (3) 及单根传递][root]，$G(\sigma_t X)$ 在任意固定时间紧区间的一阶导数至多 $C_G H_0(X)$。故任意 $|h|\le1$，
$$
           \int|G\circ\sigma_h-G|^p\,d\mu
                       \le C_G\int D^p\,d\mu_0<\infty .
$$
对固定更大的步长常数允许改变。这一步不能只从速度的一次可积性推出。现在 (2) 右侧是 $a_\psi-a_f=\Delta\rho_{f,1}$ 加上 $a_\psi\circ\sigma_{\log r}-a_\psi$，后一项以单位步和最后余步作望远镜。每步取 $p$ 次幂，用不变性和次加性即得 (3)。分离参考规范按比值消去。

由可数表分离性，取固定的 $f_1,f_2$ 使
$$
                  m=\int|a_{f_1}-a_{f_2}|\,d\mu>0 .
$$
该值有限，因差是根比对数的一步增量。每个 $r$ 至少有一枚 $f$ 满足 $\int|\Delta\rho_{f,r}|\,d\mu\ge m/2$。

**同一水平的双向跨越。** 写 $\rho=\rho_{f,r}$。若不存在 $h\in\mathbb R$ 及 $X,Y\in\mathcal K$ 使
$$
       \rho(X)<h-\delta<h+\delta<\rho(TX),\qquad
       \rho(TY)<h-\delta<h+\delta<\rho(Y),                          \tag{4}
$$
则将每条 $\rho(Z)$ 到 $\rho(TZ)$ 的升区间、降区间分别从两端削去 $\delta$，剩余开区间的并 $U,V$ 互斥。取 $H(x)=\int_0^x(\mathbf1_U-\mathbf1_V)$，则
$$
             \Delta(H\circ\rho)\ge
                    |\Delta\rho|-\min(4\delta,2|\Delta\rho|).
$$
因为未削去的部分完全同向，被削去的长度至多 $2\delta$。用 (3)，
$$
             m/2\le\int|\Delta\rho|\,d\mu
                        \le C\delta^{1-p}(1+\log r).
$$
故取足够小的固定 $c_0>0$ 和
$$
              \delta=c_0(1+\log r)^{-1/(1-p)}
$$
必能实现 (4)。选 $q_r=e^h$，利用严格余量可微调为有理数。概率情形 (3) 第二行可去掉 $1+\log r$，于是 $\delta$ 取常数即可。

## 同心两窗的磁荷误差

以下在单位距二点为一的紧切线族工作，允许再乘紧正区间的常数。令 $Z$ 表 (4) 中的 $X,TX,Y,TY$ 之一，单向版只需 $X,TX$。两窗读数为
$$
          A=Z(f),\qquad B=Z(q_r\psi_r),\qquad g=g_Z(r).
$$
由 (2) 的统一有界性和阈值位于两读数之间，$q_r F_Z(\psi_r)$ 与 $F_Z(f)$ 都在固定正紧区间。又 $F_Z(\psi_r)\asymp g$，故 $q_rg\asymp1$，由滑动幂得所称 $q_r$ 范围。两窗方差分别有统一上界，且
$$
                     0\le E AB\le C g .                            \tag{5}
$$
确实 $\int \psi_r(y)K_Z(x-y)\,dy\le C g^2$ 对 $x$ 在固定紧盒上一致，由 $S_{\log r} Z/g$ 的局部可积二点包络得出。再乘 $q_r$ 即可。

记 $M_A(t)=E e^{itA}$，$H_A(t)=\mathcal L_Z(\sin(tA))$，其它下标类同。对任意固定实 $t$ 紧区间，
$$
  \boxed{\quad
     M_{A+B}(t)=M_A(t)M_B(t)+O(g),\qquad
     H_{A+B}(t)=M_A(t) H_B(t)+O(1).
  \quad}                                                           \tag{6}
$$
这与远移展开不同，$A,B$ 可以在整个小窗上重叠。为证，在近似原格上，取包含两个窗的半径 $C r$ 的物理盒。写 $L$ 为[远端磁泛函 (2)–(3)][charge]在该盒的密度，以场单位归一，即每个自旋图样取给定图样的远端磁化系数除以格场单位。则 $L$ 递增，$E L=0$，$\|L\|_\infty\le C/g$，$\operatorname{Cov}(L,A)\to\int f$。递增性由给定自旋后的 FKG 和远端极限，范数由[有号图样 (1)][odd]和滑动幂给出。这里先固定 $r$ 送格距趋零，格上 $g$ 可取相应单位下的距离 $r$ 二点平方根。无需在分布场上逐点读密度。

对实 $\sin(tA)$ 或 $\cos(tA)$，记为 $F$，则 $|t| A\pm F$ 递增。若 $G$ 为 $L e^{itB}$ 的任一实分量，则
$$
                    L+|t|\|L\|_\infty B\ \pm G
$$
也递增，直接对两份有序配置作差即可。以 FKG 比较两边的四种符号，再将相应两项相加，有
$$
       |\operatorname{Cov}(F,G)|
         \le |t|\operatorname{Cov}(A,L)
               +t^2\|L\|_\infty\operatorname{Cov}(A,B)\le C .
$$
若 $G$ 只读 $e^{itB}$ 的实分量，上盖改为 $t^2\operatorname{Cov}(A,B)$。合并实虚部并用 (5) 即得 (6)。格上的线性读数和固定盒内指数读数由[磁荷传递][charge]换回连续场。

## 两个可能的首根

记 $y_A,y_B$ 为两窗各自的首根，$y$ 为 $A+B$ 的首根。由 (4) 及紧正界，$|y_A-y_B|\ge c\delta$；单向版 $\delta$ 是正常数。首根单纯、紧性及单窗分离斜率给
$$
        M_I(t)\ge c(y_I-t)\quad(0\le t\le y_I),\qquad
        -M_I'(t)\ge c\quad(|t-y_I|\le c'),\qquad I=A,B .
$$
对 $B$ 使用 $S_{\log r}Z/g$ 的紧性和 $q_rg\asymp1$。所有固定阶径向导数在固定实紧区间有统一上界。由首根单调性，$y\le y_*:=\min(y_A,y_B)$，故 (6) 给
$$
         0\le y_*-y\le Cg/\delta,\qquad
         -y M'_{A+B}(y)\asymp M_{\rm late}(y)\gtrsim\delta .       \tag{7}
$$
其中 $\rm late$ 是首根较晚的一枚。第二式的细节是第一式迫使较早一枚的 $M$ 在 $y$ 处至多 $Cg/\delta$。对 (6) 首行用步长 $\sqrt g$ 的实差商和统一二阶上盖，导数误差为 $O(\sqrt g)$。乘积求导的主项为较早一枚的负斜率乘 $M_{\rm late}$。其它项均为 $o(\delta)$，因为 $\delta$ 至多付对数幂损失，$g\le C r^{-\alpha}$。

按[换序稿的远腿](switch.md#首根处的一条远腿)记 $p_Z(w_r)=H_{A+B}(y)/(-y M'_{A+B}(y))>0$。由 (6)–(7) 得
$$
       \boxed{\qquad
       p_Z(w_r)\le C\delta^{-2}\quad(y_A<y_B),\qquad
       p_Z(w_r)\ge c/g\quad(y_B<y_A).
       \qquad}                                                     \tag{8}
$$
第一种情形 $M_A(y)\le Cg/\delta$，且 $H_B(y)=O(1/g)$，所以分子至多 $C/\delta$。第二种情形 $H_B(y)\ge c/g$，这是把大窗换为单位窗，使用[远端严格 Rayleigh][ray]，再以 $|y-y_B|\to0$ 和紧性取统一下界。此时 $M_A(y)\ge c\delta$，(6) 的常数误差可吸收，分母按 (7) 就是同一 $M_A(y)$ 的量级。

因此 $X,TX$ 间的远腿比在一个方向至少为 $c r^\alpha\delta^2$，$Y,TY$ 间在另一个方向也如此。将 $TX,TY$ 换为 $S_\tau X,S_\tau Y$ 只付固定倍率常数。由[分裂比 (7)](switch.md)及二点固定倍率幂界，得到 (1)，可取 $P=2/(1-p)$。单向版同理，只用一对并取固定 $\delta$。这完成所列条件结论。

## 核验边界

两方向的共同阈值需要 (3) 的 $p<1$ 版本，不能只用一次可积性。此处要求的 (1) 是**相对**根分裂的放大，绝对根差仍随 $d$ 趋于零。要由此证明 C，一种充分输入是在上述两尺度对称窗上排除 $r^{\alpha'}$ 量级的双向比值，任取 $1/2<\alpha'<\alpha$。目前未得到这种原格上盖。

[avg]: ../../20261211-ising-c4-07-radial-comparison/orbit/average.md
[trace]: ../../20261211-ising-c4-07-radial-comparison/orbit/trace.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[root]: ../gauge/root.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[zero]: ../../20261211-tangent-uniqueness/field/first-zero.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[ray]: ../../20261211-scale-rigidity/zero/remote.md
