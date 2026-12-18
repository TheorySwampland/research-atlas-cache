# 二次速度在另一枚应力处挖孔

用[原壳 (2)–(3)][shell]、[局部接触 (1)–(5)](contact-field.md)、[格上混合的四种幂 (1)、(3)][base]、[正场赔率 (12)][mass]及候选前件。先做近区估计，随后用于[双迹的磁微分](double-trace.md)。$R$ 大，$T=R^3g_R,\ t=\log R,\ h=s/T$，$s$ 在固定正紧段。用 $\alpha_0,\gamma_0$ 表滑动下、上幂，满足
$$
          \tfrac12<\alpha_0\le\gamma_0<\tfrac34,\qquad
   c(r/R)^{\gamma_0}\le g_R/g_r\le C(r/R)^{\alpha_0}.
$$
这里换下标以免与磁压指数混淆。

选 $0<\delta\ll\eta\ll\beta\ll1$，后三者依次从右到左取得足够小。置
$$
         d=2^m\asymp R^{1-\beta},\qquad
                 \rho=R^{1-\eta},\qquad L=R^\delta .
$$
只用距在 $[\rho/4,4LR]$ 的点对。采用半宽 $d$ 的截断迹 $\theta=\Theta^{[m]}$，关于每个坐标镜对称，可先对所用的壳与修正取立方群平均。按坐标变换，[实源 Ward][ward]、模板、单端估计均保留。加源后置
$$
       \mathcal T_h(x)=B(x)+I\,\mathcal D_h(x)/3,\qquad
       \mathcal D_h(x)=\theta(x)+3h_x\sigma_x,\qquad
       E_h^{\,r}(x)=\theta(x)+\lambda(t) h_x\sigma_x.
$$
上标 $r$ 只标记已扣除大尺度主项的读数，$E_h^{\,r}$ 不表示期望。本页均值另写 $\mathbb E_h$。零场下 $\mathcal D_0=E_0^{\,r}=\theta$，$B$ 是固定无迹模板。

## 两个空间矩的近端

对 $\rho/4\le a=|x|\le R$，令 $z_a=a/R$，$w=w(t)$ 如[局部接触稿](contact-field.md)。下面两式以同样的常数约定成立，
$$
 \boxed{\begin{aligned}
   |\operatorname{Cov}_h(\mathcal D_h(x),\mathcal D_h(0))
                   -\operatorname{Cov}_0(\theta(x),\theta(0))|
       &\le C a^{-6} z_a^{2\alpha_0},\\
   |\operatorname{Cov}_h(E_h^{\,r}(x),E_h^{\,r}(0))
                   -\operatorname{Cov}_0(\theta(x),\theta(0))|
       &\le C a^{-6} w^2(1+|\log z_a|)^2 z_a^{2\alpha_0}.
 \end{aligned}}                                                      \tag{1}
$$
对 $R<a\le4LR$，零场项绝对值至多 $C a^{-6} w^2$，有场项分别至多 $C R^{-6} e^{-ca/R}$ 及 $C R^{-6} w^2 e^{-ca/R}$。这里和下文，$C$ 可吸收 $a/R$ 有上盖情形。对小 $\beta,\delta$ 可使
$$
                   (LR)^3 d^{-3-\tau}\le R^{-c_0}                  \tag{2}
$$
成立，$\tau>0$ 是原壳余量。于是将 $\theta$ 的档换成任一半宽与 $a$ 成固定小比例的旧稿截断，在局部预测上只付 $a^{-3} R^{-c_0}$。在只需零场的估计时用 $a$ 替代 $R$ 的物理半径。对正场的远段只换成与 $R$ 成固定小比例的壳。

说明 (1)。两个端点各取半宽 $c a$ 的小盒，$c$ 为固定小数，开盒彼此分离，且包含各自截断支撑。给定两盒以外的全部值，盒内条件独立，故可将每端换成自己的条件均值。乘上 $a^3$ 后，零源预测为有界偶函数。按[局部接触 (1)–(4)](contact-field.md)，对第一行两端的有场预测及其关于 $hT_a$ 的一阶导数有界。第二行两端有上盖
$$
                   C w(1+|\log z_a|).
$$
这是因为用小盒的局部斜率时上盖为 $Cw$，而按[截距稿 (2)](intercept.md)，小盒斜率与 $\lambda(t)$ 相差至多 $Cw(1+|\log z_a|)$。每个截断的多项式误差由 (2) 吸收。此论证对固定比例盒的取整无影响。故分别将两端预测函数换成零场版本，支付相应两份上盖乘
$$
                     h T_a\le C z_a^{3-\gamma_0}.
$$
需要估计的是两份零场预测或其乘积在**改变全格背景时**的均值变化。

以下给出统一界。设有界 $F$ 支在半径 $C a$ 内，$F$ 关于翻号为偶。背景在半径 $4R$ 内有绝对强度至多 $C/T$，外面任意。则
$$
       |\mathbb E_h F-\mathbb E_0 F|
                       \le C\|F\|_\infty z_a^{2\alpha_0}.
$$
若还关于任一过零点的坐标镜为奇，右边可改为
$$
                 C\|F\|_\infty z_a^{\sigma},
                \qquad 2<\sigma<\min(1+2\alpha_0,3-\gamma_0).         \tag{3}
$$
事实上，先给定半径 $2R$ 盒外全部图样，盒内按零场实源密度倾斜。把 $F$ 减去零场均值，指数从外到内按二幂环带恢复。新增半径 $l$ 的一档，指数差在条件一次范数至多 $C(l/R)^{3-\gamma_0}$，用[局部实源][source]的条件磁矩和指数上盖。该差只读距原点至少 $c l$ 的记录。$l\gg a$ 时把 $F$ 投到 $c l$ 外，[四种幂 (3)][base]给 $(a/l)^{2\alpha_0}$，另有镜奇时给 $(a/l)^{1+2\alpha_0}$。该零场投影在给定更外图样时仍有效，未使用变源模型自身的镜奇混合。最内一档直接用有界性，实分母有共同下界。由几何求和即得两式。若 $a$ 是 $R$ 的固定比例，直接用平凡界。对两份零场预测及其积使用第一式即得 (1)，各自的均值乘积也有此估计。远段的零场用[局部接触稿 (3)](contact-field.md)的壳上盖，有场用两个 $R$ 级盒的有场预测后再用完整正场环带，得到所述指数界。

## 内边界的镜奇增益

固定 $b\in\{1,2,3\}$，记
$$
        v^b(u)=2u_b u-|u|^2 e_b .
$$
取光滑径向截断 $f_\rho(u)=f(Ru/\rho)$，只在 $\rho/R\le |u|\le2\rho/R$ 变化，内为零，外为一。张量
$$
        H^b(x)=\frac R\rho
          \big(v^b\otimes\nabla f_\rho\big)(x/R)
$$
在壳上有界，可取对称部分。取 $\varphi(u)=u_b$ 于半径 $3L$ 内，用半径 $4L$ 截断。变源为 $h_x(q)=(s+q\varphi(x/R))/T$。设
$$
    I_b(q)=\rho^3\sum_x H^b(x):
       \operatorname{Cov}_{h(q)}(\mathcal T_{h(q)}(x),\mathcal D_{h(q)}(0)).
$$
则对某个 $\sigma'>2$，
$$
              |I_b'(0)|\le C(\rho/R)^{\sigma'} .                    \tag{4}
$$
解释二次速度为什么足够。对 $|q|\le c/L$，每个乘积在两个半宽 $c'\rho$ 的分离盒上作预测。乘 $\rho^6$ 后预测均有界，换成各自零场预测的费用合计 $O((\rho/R)^{3-\gamma_0})$。两份单独全格均值都至多 $C R^{-3}$，由局部 $R$ 级盒内的条件上盖及 (2)，扣除均值的费用至多 $O((\rho/R)^6)$。因此只剩有界的零场预测函数之积按 $H^b$ 加权平均。它在翻号下为偶，在第 $b$ 个镜下为奇。确实镜反射 $S_b$ 使 $v^b(S_b u)=-S_b v^b(u)$，其余向量和应力按通常张量变换，两个条件盒也作相同的镜反射。由 (3)，$|I_b(q)|\le C(\rho/R)^\sigma$。

对任意固定 $n$ 还有 $|\partial_q^n I_b|\le C_n L^{C_n}$。在两盒内按[局部实源][source]未除分母的复导数先积掉两端，零场换壳余项也有 (2) 的控制，外区新增窗分成 $R$ 大小的盒用固定次矩。壳点数 $O(\rho^3)$ 正被归一化吸收。用步长 $(\rho/R)^{(\sigma-2)/3}$ 的高阶差分取一次导数。先固定足够高的阶数，再取 $\delta$ 对 $\eta$ 充分小，使步长的高次幂压住 $L^{C_n}$ 且所有采样点均在所需实段，即得 (4)。

在以 $R$ 为单位置入 Ward 式时，该项还须乘 $(R/\rho)^2$。只用普通偶混合的 $2\alpha_0$ 不够，须利用整张内边界的镜奇性。

[shell]: ../../20261212-ising-trace-ward/shell.md
[base]: ../../20261211-conformal-locality/field/base.md
[source]: ../../20261212-ising-trace-ward/source.md
[mass]: ../../20261211-tangent-uniqueness/entropy/mass.md
[ward]: ../../20261212-ising-trace-ward/background.md
