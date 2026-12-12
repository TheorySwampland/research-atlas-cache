# 单切线的临界热波刚性

本端 ising-c2-08，Lacia。取[单倍率等号与幂混合](spectrum.md)中题定的任一实际磁切线及其候选上游。另取本端[截锥酉 (1)–(2)、(6)](../parabola.md)、[增广代数的半侧包含 (2)](../ward/algebra.md#代数的半侧包含)、02 [标量参考波 (3)–(4)](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)、[未来锥的图与真空支撑](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)、t13v [能量界与本质自伴](../../20261211-ising-kac-fold/modular/energy.md#实时间测试及自伴性)、[楔对偶](../../20261211-ising-kac-fold/modular/wedge.md)及[两楔选定整场](../../20261211-ising-kac-fold/modular/selection.md)。未独立核验这些候选链。

## 结论

下列任意一个条件都能使**这一枚切线的整场按某个维数伸缩协变**。不要求其它切线也满足同一条件。

* 存在 $0<t<s$，使[临界指数稿 (1)](critical.md)的 $A_X(t,s)=0$。
* 存在固定 $\alpha>1$，使[单倍率稿](spectrum.md#记号与结论)的 $V_X(t,\alpha t)$ 在正轴内有聚点的一列不同 $t$ 上为零。
* [一阶响应稿 (1)](response.md#首项的双积分)的整个 $B_z$ 在正轴上为同一质量负图向量。只需导数在正轴内有聚点的一列不同参数处为零。

在 02 [单磁输入 (2)](../../20261211-ising-c4-02-entropy/front/magnetic.md)的物理解释下，第三条要求零向迹 $\mathcal U_\Theta(z)$ 在整份输出质量带上不随第二输入虚度改变。不能仅用 $J_X^*\mathcal U_\Theta$ 的压缩代替。没有证明实际模型必出现上述等号。

第一条由 [临界差下盖](critical.md#结论)及单调性给 $V_X(t',s')=0$ 对所有 $t<t'<s'<s$ 成立。取一个可落入该区间的倍率，得到第二条。第三条的解析性由[一阶响应](response.md#首项的双积分)直接给出。因此只须证明[单倍率稿 (1)–(2)](spectrum.md#记号与结论)的 Bessel 混合在真实网中必为固定点。

## 混合子空间上的两个几何作用

下文用 $2du\,dv-dy^2$，相位为 $u\alpha+vb-yk$，$2\alpha b=M^2+k^2$。本页 $\alpha$ 改指光向动量。令
$$
    \mathscr H_{\rm mix}
       =L^2(db\,dk/b)\otimes\mathcal I\mathscr L
                       \subset\mathscr H_X .
$$
该空间约化全部平移、右楔推进 $U_B$ 和 $Q=b(Y^2+h)$，$Y=i\partial_k$。用参考侧坐标，写 $\Psi_w(z)$ 为单磁点波乘一个有界 $\delta$ 权 $w(\delta)$，
$$
    \Psi_w(z)(b,k,m,\delta)
       =w(\delta)\exp\!\left(
                i z_u(m^2+k^2)/(2b)+i z_v b-i z_y k\right).
$$
先取正能量管点。$\Psi_1$ 正是原单磁点波，$d=1/2+\delta$ 在本页先按变量读。按 02 参考波 (3)–(4) 及本端截锥稿 (6) 的换元，
$$
  \begin{aligned}
     e^{icQ}\Psi_w(z)
          &=\Psi_{w\gamma^d}(T_c z),\\
     T_c(u,v,y)&=(\gamma u,v+c\gamma y^2,\gamma y),
                    \qquad\gamma=(1-2cu)^{-1}.
  \end{aligned}                                                       \tag{1}
$$
这里把 $\gamma^d$ 当作 $\delta$ 的乘子，沿 $c=0$ 连续选幂。可在每一份参考量纲先作运算，因为质量分解的常数不依赖点和 $c$。在右楔 $W=\{u<0<v\}$ 内的实光滑紧窗可取实边界，由变换后测试的非退化坐标变换和动量快降，且 $d$ 在固定紧段。这一步不主张 (1) 已给真实场的算子恒等式。

令 $A(S)=e^{iS\alpha}$，$C_S=V_+\cap\{u<S\}$，$K_S=-\log\Delta_{C_S}/(2\pi)$。截锥模群为
$$
       e^{itK_S}
          = A(S)e^{i(1-e^t)Q/(2S)} U_B(t) A(-S).
$$
代入 (1)。推进给 $(e^{-t}(u-S),e^t v,y)$，再取 $c=(1-e^t)/(2S)$，得到 $\gamma=e^t/(1+(e^t-1)u/S)$。平移回去后 $u$ 坐标为 $e^t u/(1+(e^t-1)u/S)$，其余坐标趋于 $e^t(v,y)$。因此
$$
             e^{itK_S}\Psi_w(z)\longrightarrow
                                \Psi_{w e^{td}}(e^t z) .
                                                                    \tag{2}
$$
管点有正能量指数支配。这样的向量张成稠密，因允许任意有界 $w$，对每一份质量谱用固定正虚时点的实平移及 Fourier 唯一性即可。右端作用为强连续酉群，由各量纲的参考测度换元直接验证。

## 未来锥真空分离

取真空图第一块 $R_S=(1+e^{-2\pi K_S})^{-1}$。它递增并强趋增广网整未来锥的图第一块 $R_\infty$，见 03 [变形整锥的标准部分](../../20261211-ising-c4-03-even-channel/outgoing.md#标准部分)。由 (2)，在 $\mathscr H_{\rm mix}$ 上，$R_\infty$ 正是对该极限酉群生成元使用 $x\mapsto(1+e^{-2\pi x})^{-1}$。确实各向量的谱特征函数收敛于一个同质量的谱特征函数，故谱测度弱收敛，可先用有界连续函数的配对再极化。每个 $R_S$ 约化 $\mathscr H_{\rm mix}$，故没有遗漏与其补空间的交叉项。于是 $\mathscr H_{\rm mix}$ 与特征值一空间正交。

记 $\mathcal M$ 为增广网整锥代数，$E$ 为真空支撑。由 02 轴图稿，$1-E$ 恰是 $R_\infty$ 的特征值一投影，故全部单磁测试波都在 $E\mathscr H_X$。从这里到 $E=1$ 可用同稿的[乘积归纳](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)。这里指出对增广网的适用性。$\mathcal M$ 包含未来锥内全部实际磁窗的谱代数，相应磁场多项式的真空向量已经稠密。若 $A\in\mathcal M$ 消灭真空，其向未来平移的紧光滑平均 $A_g$ 仍从属于该代数，并与伴随一起保持能量光滑域 $\mathcal D_\infty$。若 $A_g X(f_1)\cdots X(f_n)$ 已消灭真空，取自然乘积域上的闭包，形式伴随含 $\mathcal D_\infty$，所以可闭。该闭包从属于 $\mathcal M$，核投影支配 $E$，故消灭 $X(f_{n+1})\Omega$。这给所有次数，因而 $A_g=0$，去掉平均即得真空分离。此处仅用增广网包含实际磁窗及保持向未来的平移，不要求两张网有相同的截锥长度。

现在才在全部空间上使用 $V(t)=\Delta_\mathcal M^{-it/(2\pi)}$。由 (2)，
$$
      V(t)\Psi_w(z)=\Psi_{w e^{td}}(e^t z).
                                                                    \tag{3}
$$
又由 Borchers 关系，$V(t)$ 将物理平移按 $e^t$ 放大，保持真空并与保向保时 Lorentz 群对易。因此它把 $\mathcal M(V_++a)$ 送到 $\mathcal M(V_++e^t a)$，且保持 $\mathcal D_\infty$。这些结论没有预设该群对楔或有界菱形有几何作用。

## 变倍率的右楔逼近

定义真实单磁场的酉共轭
$$
      Y_t(x)=V(t)X(e^{-t}x)V(t)^* .
$$
分布记号约定 $Y_t(f)=V(t)X(e^{3t}f(e^t\,\cdot))V(t)^*$。$Y_t$ 对同一物理平移和 Lorentz 群为协变标量。实窗下它在 $\mathcal D_\infty$ 上本质自伴，且在紧 $t$ 段上有共同的能量图上盖及对固定光滑能量向量的连续性，均由 t13v 能量稿和上述换元得到。依 (3)，$Y_t(x)\Omega=\Psi_{e^{td}}(x)$ 按窗解释。

取实 $f\in C_c^\infty(W)$，实 $\chi\in C_c^\infty((-\infty,0))$。将证存在某个过去方向的平移 $a$，使
$$
       \eta=\int\chi(t)Y_t(f)\Omega\,dt
           \ \in\ \overline{\{A\Omega:
              A=A^*\in\mathcal W(W)\cap\mathcal M(V_++a)\}} .
                                                                    \tag{4}
$$
这里 $\mathcal W(W)$ 为磁场楔代数，也是内菱形增广网的楔代数。可对横坐标分小片，再用保持 $W$ 的横向平移将每片中心移到 $y=0$。因 $Y_t$ 已有平移协变，移回时只改变所用的大未来锥，有限片可取共同更大的锥。因此只考虑 $f$ 支撑足够贴近横轴零点，使对 $x=(u,v,y)$ 在其支撑和 $t\in\operatorname{supp}\chi$，
$$
                2|u|v>(e^{-t}-1)y^2 .
$$
将 $x$ 视为目标点。取
$$
          c=\frac{1-e^t}{2|u|}>0,\qquad
          T_{-c}x=(u/e^t,v-c y^2/e^t,y/e^t)\in W .
$$
所有这些 $c$ 在正紧段上，$\gamma$ 在原像点的值恰为 $e^t=1+2cu$。按 (1)，先对 $t$ 改为 $c$，再将 $x$ 改为原像点 $z$，得
$$
 \begin{aligned}
         \eta&=\int_0^\infty e^{icQ}X(g_c)\Omega\,dc,\\
       g_c(z)&= f(x)\chi\big(\log(1+2cu)\big)
                    \frac{2|u|}{1+2cu}\,|\det DT_c(z)|,\qquad
                             x=T_c z,\quad u=x_u .
 \end{aligned}                                                       \tag{5}
$$
窗口在所用原像片外补零，关于 $c,z$ 光滑且共同紧支在 $(0,\infty)\times W$，因为上述全部余量严格为正。等式可先在磁谱中对光滑测试配对后换元，两端普通向量的连续性保证 Bochner 积分。无需对未涂抹的场作点态酉共轭。

按[增广网半侧包含](../ward/algebra.md#代数的半侧包含)，$e^{icQ}\mathcal W(W)e^{-icQ}$ 是顶点 $(-1/(2c),0,0)$、截于 $u=0$ 的未来截锥代数。因 $c$ 在正紧段，该代数包含于 $W$ 的代数且包含于同一枚足够大的 $\mathcal M(V_++a)$。实 $g_c$ 的自伴磁窗可在真空上用其实谱截断逼近，经酉共轭仍为有界自伴代表。先取有限实 Riemann 和、再逐项取谱截断，得 (4)。选 $a$ 时也让 $\operatorname{supp}f\subset V_++a$，于是每个 $Y_t(f)$ 从属于同一枚大未来锥代数，由上一节给出的锥平移协变即可。

## 从共同锥真空波到真正的楔从属

写 $\mathcal N=\mathcal M(V_++a)$，$A_n=A_n^*$ 为 (4) 的逼近列。此处不给 $\|A_n\|$ 共同上盖。对 $C'\in\mathcal N'$ 且 $C'\Omega\in\mathcal D_\infty$，
$$
       A_n C'\Omega\longrightarrow C'\eta
               =\int\chi(t)Y_t(f) C'\Omega\,dt .                   \tag{6}
$$
第一步因 $A_n\in\mathcal N$，第二步因各 $Y_t(f)$ 从属于 $\mathcal N$。由上一节，$\mathcal N$ 对真空循环分离。$\mathcal N'\Omega\cap\mathcal D_\infty$ 在每个固定正能量幂图中稠密。具体地，$\mathcal N'$ 在向过去的时间平移下向内。对 $C'\Omega$ 按严格负时间紧窗平滑仍是 $\mathcal N'$ 中有界算子的真空向量，且落在 $\mathcal D_\infty$。给定目标能量图向量，先以这样的时间近似单位在图中逼近。固定平滑后，用 $\mathcal N'\Omega$ 在普通范数中的稠密性逼近平滑前的输入，平滑算子从普通范数到每个能量幂图有界。

取 $B\in\mathcal W(W)'$ 任意有界算子。对上述稠密集合中的 $\xi,\zeta$ 有
$$
         \langle A_n\xi,B\zeta\rangle=\langle B^*\xi,A_n\zeta\rangle .
$$
两端各按 (6) 取极限，再用 $Y_t(f)$ 在紧 $t$ 段的能量图界和图稠密性，即对一切 $\xi,\zeta\in\mathcal D_\infty$ 得
$$
       \int\chi(t)\big(
          \langle Y_t(f)\xi,B\zeta\rangle
                      -\langle B^*\xi,Y_t(f)\zeta\rangle\big)dt=0 .
$$
每次 $\chi$ 所用的大锥可以不同，因为上式已在固定的 $\mathcal D_\infty$ 上。由连续性，括号对每个 $t<0$ 为零。由实窗本质自伴及 $\mathcal D_\infty$ 的核性质，$B$ 保闭包的域并与闭包对易。详细地先取 $\zeta\in\mathcal D_\infty$，在 $\xi$ 上用伴随定义，得到 $B\zeta$ 在域中且 $Y_t(f)B\zeta=B Y_t(f)\zeta$，再由闭图扩张到全部域。故 $Y_t(f)$ 从属于 $\mathcal W(W)$。

这是对共同分离锥内两族代表的比较。仅有真空向量在不同楔实空间各自归属时，(6) 没有共同的稠密核，不能替换此步。

## 两楔选定

实光滑磁窗生成楔代数。故对每个 $t<0$ 有
$$
          V(t)\mathcal W(e^{-t} W)V(t)^*\subset\mathcal W(W).
$$
按 $Y_t$ 的协变性同式对任意平移、转动及推进的楔成立。将同式用于对楔，取交换子代数并用楔对偶，得到反向包含。于是对此同一 $V(t)$，题定两枚楔也都取等。

把 $X(e^{-t}\,\cdot)$ 和 $X$ 分别按同一正 Gaussian 探针方差一归一，都是实际切线。前者可用原 Hilbert 空间实现，其时空楔 $W_0$ 代数就是 $\mathcal W(e^{-t}W_0)$，因为正的磁场归一常数不改变实场所生成的代数。按 t13v [两楔选定](../../20261211-ising-kac-fold/modular/selection.md)，归一场律相同。恢复单位距标定，得到 $\sigma_{-t} X=X$。任意 $t<0$ 皆有此式，所以整条伸缩轨道固定。正的场振幅因子由群律和连续性必为一个幂。由 (1) 的 Laplace 唯一性，原先允许的 $\pi$ 也只能是单点。

**范围**　这里只证明任一枚切线上的所列等号足以使该条固定。全模型的固定点存在仍须在至少一枚实际切线上证明等号，完整 Comparator C 还需排除其余非固定切线或独立的原格选择。
