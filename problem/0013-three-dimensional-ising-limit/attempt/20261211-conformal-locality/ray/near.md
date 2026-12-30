# 趋向固定切线时的双迹剪切系数

Lacia。取题定临界 Ising 模型的实际磁切线，以单位距离磁二点为一。沿用 03 [归一化迹波 (3)][relative]、[长度传递][common]，02 [点源 (1)–(2)][source]、[壳恢复 (1)–(4)][restore]、[场恢复 (1)–(4)][field]、[球谐首项 (1)–(4)][tower]、[双迹点 (1)][point]、[迹对正核 (1)–(3)][trace]及各自候选上游。用本端[共形提升](../ward/sum.md)、[球面传递](../radial/space.md)、[初级性](../radial/primary.md)、[应力定标 (1)–(3)](../radial/coefficient.md)。固定点的共形输入只用于一条极限切线。

## 结论

令 $b(X)=\langle\Theta(0)\Theta(e_1)\rangle_X$，取
$$
      P(X)=\sum_{n\in\mathbb Z} e^{-\delta|n|}
                               \sqrt{b(\sigma_n X)} .
$$
取 $\delta>0$ 充分小，尤其 $\delta<2\alpha-1$，其中 $\alpha>1/2$ 为体磁下幂。记
$D_X(r)=\int_0^1 A_X^\Theta(r,w)\,dw$ 为 02 的双迹二阶外系数，$r$ 为距离。固定 $K<\infty$，则存在 $c_K,C_K,b_K>0$，使
$$
 \boxed{\qquad
     0<b(X)\le b_K,\quad P(X)\le K\sqrt{b(X)}
       \quad\Longrightarrow\quad
           c_K b(X)\le D_X(1)\le C_K b(X).
 \qquad}                                                           \tag{1}
$$
特别在这份邻域及这条相对幅度限制下，02 [双迹表][table]的 $G_X$ 不可能恒零。确实其 (2) 在两频相同处给 $D_X$ 的七维径向变换。若该变换支在零，$D_X$ 是多项式，与 $D_X(r)=O(r^{-5})$ 及 (1) 冲突。没有由此排除远离固定点的回归。$D_X(1)$ 是带号积分，证明不先假设它逐条非负。

## 两个单位的换算

在欧氏空间中取单位方向 $n$，记 $O_n=\Theta(n/2)\Theta(-n/2)$ 为分离插入。用 02 球谐首项 (1) 的几何单位，即 $\lambda_2(T^E:B)=B$ 对无迹对称 $B$。则
$$
                  \lambda_2(O_n)=-D_X(1)(nn^\top-I/3).
                                                                    \tag{2}
$$
说明符号和两侧的联系。由旋转，左边为括号乘一个标量。取 $n$ 为空间纵轴，时间为零，两点的 $u$ 间距为 $1/\sqrt2$，$v$ 次序相反。02 双迹点 (1) 的二次系数为 $-D_X(1)/2$。另一方面 $T^E_{nn}-\operatorname{tr}T^E/3$ 的同一系数为 $1/2$。确实纯空间指标无 Wick 相位，去迹项在低质量首项中消失，纵轴上的 $T_{nn}$ 在光壳读 $(a/\sqrt2)^2 U$，其中 $T_{uu}$ 的单位是 $a^2U$。两点上的迹各有同一 Wick 符号，乘积为正。

若直接取球面稿 (3) 的 $(s,-ip)$ 作收缩，纯空间平方自带一个负号。把 $T^E$ 自身的读数也用同一收缩去除，所得正是上面几何单位的系数。这里使用实时间二阶系数和欧氏外系数的换时，不要求在锐面上定义两个无界点的乘积。具体沿用 [t13y 插入稿的换时段][insert]（只用“从实时间到欧氏外系数”中移入正虚间隙的证明，不取 $G_X=0$）。对两点的后缀动量取正谱延拓，物理光轴系数及其二阶读数是多项式有界的分布。用空间小窗及后缀时间 Schwartz 核在正谱上插 $e^{-sE}$，二幂盒上两腿上盖允许把低质量首项移进每个正间隙。于是其 Laplace 值由[球面稿 (3)][quadrupole]的欧氏 $\lambda_2$ 收缩给出，共同移到更早时间的因子在二阶不贡献，因零、一次项为零。该欧氏系数在两点分离处实解析，可将球谐外传的主项用与球外应力的配对及误差极限读取，或用插入稿的同一解析性。沿实空间的固定非零距离，把小虚间隙移至零，延拓在该点附近正规，故分布边值就是零时读数。02 双迹点 (1) 在同一实开盒中给光滑代表。两次计算的比例即为 (2)。

## 归一化波的极限

取任意 $b_i=b(X_i)\downarrow0$ 且 $P(X_i)\le K\sqrt{b_i}$ 的列。取子列使 $X_i\to X$，$b(X)=0$，故按[迹判据](../stress/trace.md)与共形提升，$X$ 尺度固定且磁场共形协变。令 $O_i=\Theta_i^E/\sqrt{b_i}$。按 03 归一化迹波稿，取共同子列使 $J_i=J_{\ell,i}/\sqrt{b_i}$ 在每个偶 Schwartz 质量窗上强趋静止自旋零的 $J_*$。记极限质量谱为 $\rho_*$，原列及极限都有
$$
         \rho_*([L,2L])\le C_K L\max(L,L^{-1})^{2\delta},
                 \qquad \int M^4e^{-M}d\rho_*=4\pi .               \tag{3}
$$
同一结论也可沿自由超滤子读。极限的 $J_*[M^2]$ 是真实内部点源。优先在质量负阶解释，乘 Fourier 支在 $[-r,r]$ 的偶 Schwartz 窗 $\chi$ 后，原像 $M^2\chi$ 的零次值为零，故每份原列有真长度支在 $[0,r]$。按变动共同带稿用连续平台传到极限。增长由 (3) 得，静止自旋、实性、翻号偶、镜字符由同稿首节传递。

用 02 点源稿和场恢复稿，得到 $X$ 上的一枚实标量插入 $O$，其真空质量波为上述 $J_*[M^2]$，按欧氏迹的符号约定。它的二点在单位距离为一，**不是** $X$ 自身的迹。原列与极限在物理能量 $\le L$ 上的真空腿累计范数均至多
$$
                  C_K L^3\max(L,L^{-1})^\delta .
$$
确实每个 $M\le L$ 的二维外动量在质量壳上的体积至多 $C L$，内部平方权为 $M^4$。因此 02 壳恢复和场恢复给原列及极限的半径 $r$ 壳代表上盖
$$
              \|[O_i]_{\mathcal E_r}\|_\infty,\quad
              \|[O]_{\mathcal E_r}\|_\infty
                      \le C_K r^{-3}\max(r,r^{-1})^\delta .          \tag{4}
$$
这是在每个 $r$ 先换单位，再用增长阶 $3+\delta$ 的单位球上盖。对实局域条件的常数可取一，因原列为真实点场，目标由场恢复 (2) 后的实定位也可取一。故常数只读归一化后的累计上盖，未将原来的 $O(1)$ 除以 $\sqrt{b_i}$ 当作共同界。

## 向外系数随列传递

写欧氏坐标为时间 $e_0$ 及空间 $e_1,e_2$，取
$$
        n_\pm=(e_0\pm e_1)/\sqrt2,\qquad
        A_i=O_i(n_+/2)O_i(-n_+/2)-O_i(n_-/2)O_i(-n_-/2).
$$
定义 $A$ 同式换入 $O$。实体镜差使这份读数只含角阶至少二，且按 (4) 取分离小球壳有共同 $L^2$ 上盖。由 (2)，
$$
       \lambda_2(A_i)=-[D_{X_i}(1)/b_i]\,
                          (e_0 e_1^\top+e_1 e_0^\top).
$$
取外点 $R e_2$，用 $T_{01}^E$ 测试。02 球谐首项 (2) 给
$$
 \left|\langle T_{01}^E(R e_2) A_i\rangle
     +2[D_{X_i}(1)/b_i]\langle T_{01}^E(R e_2)T_{01}^E(0)\rangle
        \right|\le C_K R^{-6-\eta}.                                 \tag{5}
$$
这里先条件到半径 $R/2$ 外，最后一腿的壳费用为 $O(R^{-3})$。球谐上盖也先给 $|D_{X_i}(1)/b_i|\le C_K$，沿子列取极限 $d_*$。

逐个固定 $R$ 时 (5) 中两种分离矩均收敛至 $X$ 上的目标矩。对前者特意选了**中间时间**的应力插槽。两外腿是按 (3) 及共同外动量传递得到的强热波，间隙 $1/(2\sqrt2)$。可先限正紧质量与有界外动量，去带由壳测度和 (3)，仍可保留一半热间隙。中间的应力点型夹着这两份剩余热时间，范数统一有界，由 02 场恢复 (3) 或应力壳给出。它在共同强测试上弱传递，具体可先取真面有界光滑磁柱，按两热间隙读成分离的欧氏应力与磁窗，传递用[分离核连续性](../trace/compact.md)和 02 [共同测试][weak]。锐面窗可先做薄层逼近，二点上盖付一致误差，再用图稠密或普通强逼近。于是点型可配两份收敛的热波。后一个二点用同一分离核连续性。故 $d_*$ 给 (5) 极限中的同一外系数，不曾把极限的迹波当成 $\Theta_X$。

## 固定点只留下初级标量

在 $X$ 的球面空间，把 $O$ 在半径 $r$ 的壳代表送回单位球，记为 $v(r)$，不含量纲因子。可先取该球内稍小的代表。由相容性和球面分隔，
$$
       v(r)=S_{\log(r/s)}v(s)\quad(r>s>0),\qquad
       \|v(r)\|\le C_K r^{-3}\max(r,r^{-1})^\delta .
$$
$S_t=e^{-tD_{\rm rad}}$ 为[球面传递](../radial/space.md)。逐本征值看，系数为 $r^{-h}$ 乘固定向量。两端的上盖使 $3-\delta\le h\le3+\delta$，故只余有限项。各项都给真实插入 $O_h$。例如取有限个不同的对数伸缩倍率，由指数函数 Vandermonde 反演，从 $O$ 的各个伸缩像中分出每份分量。这些线性组合在所有半径的外配对成立，因为径向向量就是条件到球面的代表。每份实、翻号偶且中心反演偶，均为标量。

这些 $O_h$ 都满足标量初级变换律。直接在[初级性稿 (3)–(4)](../radial/primary.md)用 $h$ 代三即可，那里对平移算子可闭性的反证只需 $h-1<1+2\Delta$，这里由 $2+\delta<1+2\alpha$ 保证。故可与磁测试作共形换元。按[任意次应力变换](../radial/coefficient.md)的壳替换，对多个 $O_h$ 和应力也可同时换元。不同 $h$ 两点系数为零，在同一 $h$ 合并向量。记
$$
       \langle O_h(x)O_h(y)\rangle
                   =c_h |x-y|^{-2h},\qquad c_h\ge0,\quad\sum_h c_h=1.
$$
前两项由球反射和本征正交，最后一项用 (3)。

## 应力定标

写 $r=|x-y|,\ V=(x-z)/|x-z|^2-(y-z)/|y-z|^2$。由反演将 $z$ 送到无穷远，和[系数稿 (3)](../radial/coefficient.md)同样，$T^E(z),O_h(x),O_k(y)$ 的三点为
$$
    c_{hk}'\,
    \frac{r^{3-h-k}}{|z-x|^{3+h-k}|z-y|^{3+k-h}}
            \big(\widehat V\widehat V^\top-I/3\big) .
$$
$h\ne k$ 时 $c_{hk}'=0$。确实在 $z=x+\epsilon n$ 处取散度，最高奇项的向量因子为
$[2-2(3+h-k)/3]n$，而应力在分离处守恒。守恒也适用于这些壳插入，因其可在固定分离盒内用磁多项式逼近。

同维时用平移 Ward 定常数。对在 $x$ 附近为常向量、在 $y$ 旁为零的紧支速度，右端是该向量对 $\nabla_x\langle O_h(x)O_h(y)\rangle$ 的配对。为核对此点，将各插入以分离小球的有界磁读数表示，以磁多项式在 $L^2$ 逼近，并同时允许两球作小平移。对[磁阶 Ward (3)](../stress/contact.md)在两球平移参数上作分布测试，右端的导数先移到测试。左侧只有远离两球的应变，由外侧壳代表一致控制。再用壳相容和分离处光滑性即得，不需要给 $O_h$ 指定任何重合点的伸缩接触。

取 $w=x-y$，令 $n$ 遍历单位球面。记上面三点矩阵为 $G(z)$。小球外向通量为
$$
   \lim_{\epsilon\downarrow0}
        \epsilon^2\int_{S^2}G(x+\epsilon n)n\,dn
          =-\frac{16\pi}3 c_{hh}' r^{-2h-2} w .
$$
确实去公共因子 $c_{hh}'r^{-2h}\epsilon^{-3}$ 后，所积向量为
$2n/3-\epsilon((n\cdot w)n+w)/r^2+O(\epsilon^2)$。由 Ward，通量等于 $-\nabla_x(c_h r^{-2h})$，故 $c_{hh}'=-3h c_h/(8\pi)$。

现在 (5) 中先送 $i$ 至所取极限，再乘 $R^6$ 送 $R\to\infty$。应力二点由[系数稿 (2)](../radial/coefficient.md)给 $C_T/2$；两个方向差在 $01$ 槽的极限为 $\sum_h c_{hh}'$。因而
$$
          \boxed{\qquad d_*=
             \lim_i\frac{D_{X_i}(1)}{b_i}
                 =\frac{3}{8\pi C_T(X)}\sum_h h c_h>0 .
          \qquad}                                                   \tag{6}
$$
此式按所取子列读。所有可能的极限均严格正，且若有比值趋零或负的反例列也能抽到这样一列，矛盾。这证明 (1)。

[relative]: ../../20261211-ising-c4-03-even-channel/ray/relative.md
[common]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
[source]: ../../20261211-ising-c4-02-entropy/vertex/source.md
[restore]: ../../20261211-ising-c4-02-entropy/beam/restore.md
[field]: ../../20261211-ising-c4-02-entropy/beam/field.md
[tower]: ../../20261211-ising-c4-02-entropy/beam/tower.md
[point]: ../../20261211-ising-c4-02-entropy/beam/point.md
[trace]: ../../20261211-ising-c4-02-entropy/beam/trace.md
[table]: ../../20261211-ising-c4-02-entropy/beam/table.md
[quadrupole]: ../../20261211-ising-c4-02-entropy/beam/quadrupole.md
[weak]: ../../20261211-ising-c4-02-entropy/infinite/weak.md
[insert]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/insertion.md
