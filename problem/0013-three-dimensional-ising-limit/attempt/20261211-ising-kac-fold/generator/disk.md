# 圆盘代数的标准实空间足以检验尺度律

**条件定理。** 固定实际归一切线。采用本端[实时间斜率 (3)–(4)](../modular/normal.md)、[局部纤维公式 (3)](../modular/split.md)、[楔和圆盘 (1)–(5)](../modular/wedge.md)，t16y [中间标记 (1)–(5)](../../20261211-scale-rigidity/traceprobe/weight.md)、[固定整片 (1)–(7)](../../20261211-scale-rigidity/traceprobe/local.md)及其前提。另用[逐槽稿 (1)–(5)](velocity.md)。由 t16v [递增锥 (1)–(3)](../../20261211-tangent-uniqueness/shell/ground/cone.md)引发，以下**不要求递增或对偶锥正性**。此处使用的是圆盘代数自身，见文末限制。

在真面空间 $L^2(\pi)$ 内，令
$$
    \mathcal K_{\rm disk}(s,x)=
       \overline{\{B1:B=B^*\in\mathcal M(D_s(x))\}}^{\,\mathbb R},
$$
其中 $D_s(x)$ 是零时开圆盘，$\mathcal M$ 由面乘法及带缓冲的重采样生成。标准实空间是实线性闭包，可以含非实函数。取固定非负光滑紧支面概率窗 $\phi$，支撑在 $D_C(0)$，$\phi_{h,x}=h^{-2}\phi((\cdot-x)/h)$。

## 结论

若 $X$ 没有尺度律，则对任意固定 $C$ 和上述窗有
$$
 \boxed{\quad
   \operatorname{dist}\!\big(V(\phi_{h,0}),\mathcal K_{\rm disk}(C h,0)\big)
                   \ \ge\ c_{X,\phi,C}\sqrt h\,g(h)
                        \qquad (h\text{ 充分小}).
 \quad}                                                         \tag{1}
$$
反之有尺度律时该距离为零。因此只须在每条切线上各自找到一枚窗、一个固定 $C$ 和一条 $h\downarrow0$ 子列使距离为 $o(\sqrt h\,g(h))$ 即可接 07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。这里 $\sqrt h\,g(h)$ 仍趋于无穷，没有对实现局部化的自伴算子范数附加限制。未证明实际切线上的这份小量。

## 实向量和两份记录

令 $U$ 是以 $x$ 为心半宽 $2Ch$ 的方片，$S$ 是固定较大片，$x$ 到 $S^c$ 至少为 $s>0$，$h\ll s$。$\Pi_S$ 为给出 $S$ 全部真面记录后的条件期望。若实二次读数 $b$ 不读 $U$ 内的记录，$F\in\mathcal K_{\rm disk}(Ch,x)$，则
$$
 \boxed{\qquad
     |\operatorname{Re}\langle (1-\Pi_S)b,F\rangle|
            \le C'(h/s)^p\,\|b\|_2\,\|F\|_2,\qquad p>1 .
 \qquad}                                                         \tag{2}
$$
这是[斜率稿 (4)](../modular/normal.md)的单幂版本，改用真空向量范数。对二次闭包只需此版本。将记录分为 $u,m,v$，分别在 $U,S\setminus U,S^c$。固定 $m$ 记两端边际为 $\nu,\rho$，联合律为 $\theta_v(u)^2\nu(du)\rho(dv)$。由斜率稿 (3)，$\|\theta-1\|_\infty\le\delta=C'(h/s)^p$，可取 $\delta<1/4$。这里 $S$ 取固定方片即可，只用在 $x$ 周围有半宽 $s$ 的共同底面。

先令 $F=B1$，$B$ 有界自伴。在乘 $\theta$ 的纤维变换后 $B$ 由 $T_m\otimes1$ 表示，$T_m$ 自伴，$F$ 表为 $T_m\theta_v$。从 $b(m,v)$ 减去给定 $m$ 的均值，不改变配对，也不增二次范数。令
$$
     b_*(u)=\int b(m,v)\theta_v(u)^2\,\rho(dv),\qquad
      q_m^2=\int\|T_m\theta_v\|_\nu^2\,\rho(dv).
$$
有 $\|b_*\|_\infty\le C\delta\|b(m,\cdot)\|_\rho$。在纤维内，含 $b_*$ 的配对至多 $C\delta\|b(m,\cdot)\|_\rho q_m$。余项为
$$
  I_m=\int b(m,v)\operatorname{Re}
                              \langle\theta_v,T_m\theta_v\rangle_\nu\,\rho(dv).
$$
取第二份独立边际 $v'$，由 $b$ 已中心化，可在括号内减
$\langle\theta_{v'},T_m\theta_{v'}\rangle_\nu$。用自伴性将差写成
$$
      \operatorname{Re}
            \langle\theta_v-\theta_{v'},T_m(\theta_v+\theta_{v'})\rangle_\nu .
$$
故 $|I_m|\le C\delta\|b(m,\cdot)\|_\rho q_m$。再对 $m$ 用 Cauchy，$\int q_m^2 d\pi(m)=\|F\|_2^2$，得 (2)，按真空向量二次闭包传递。

若只需排除距离 $o(1)$，(2) 与[逐槽稿](velocity.md)就足够。取有界 Lipschitz 磁柱 $b$，把其每枚固定光滑磁窗从 $U$ 切去，代价为 $C_b h^2g(h)$。在与 $V(\phi_{h,x})$ 的配对上费用至多 $C_b h^2g(h)^2\to0$。从 (2) 得零误差极限，再对中心 $x$ 作任意支在 $S$ 内的平滑积分，就有 $V$ 在该窗上为 $S$ 可测。下面使用中间标记放宽到 (1) 的阶。

## 把一段标记留在中心孔以外

假设没有尺度律。取 t16y [固定整片稿 (6)](../../20261211-scale-rigidity/traceprobe/local.md)的 $S,f,H$，令
$$
     \Pi_S H=0,\qquad \|H\|_\infty<\infty,\qquad
     E[H V(f)]=c_*>0,\qquad
     \operatorname{dist}(\operatorname{supp}f,S^c)\ge s>0 .
$$
用该端[权稿](../../20261211-scale-rigidity/traceprobe/weight.md)的 $W_{h,d}(x)$，均值一。$d\ll s$，$h\ll d$。现在把 $T_{h,d}$ 换成
$$
  T'_{h,d}(x)=E[W_{h,d}(x)\mid
                 \xi_{Q_d(x)\setminus Q_{2Ch}(x)}],\qquad
                  \sigma(h,d)=\sqrt{h/d}\,g(h)/g(d).
$$
$Q_b$ 均为半宽 $b$ 的方片。则仍有
$$
            T'_{h,d}(x)\asymp_C W_{h,d}(x),\qquad
                  \|T'_{h,d}(x)\|_2\lesssim_C\sigma(h,d).           \tag{3}
$$
确实 $W_{h,d}$ 逐面与一份只读所留环的非负量可比。由权稿「权的乘积与质量上盖」的两端截去步骤，可先将近端高度从 $h$ 改为 $K h$，$K$ 为依赖 $C$ 的充分大常数，远端高度从 $d$ 改为 $d/K$，费用为固定倍。然后把两端之外的面图样填定，不再读 $Q_{2Ch}$ 内及 $Q_d$ 外的面记录。这里比较用 03 [逐面两段和多项式下盖 (5)–(6)](../../20261211-ising-c4-03-even-channel/mark.md)及 05 [一圈替身](../../20261211-ising-c4-05/evolution/separation.md#只读一圈的变量)。先在格上作条件平均，再按整面、环片强收敛传递 (3)。故每个固定 $h,d$ 仍有确定的上确界。

把 $T'$ 代入权稿的 $\bar T$、$\Lambda$，得 $\Lambda'_{h,d}\asymp_C\sigma(h,d)^2$，记 $R'_{h,d}=T'_{h,d}/\Lambda'_{h,d}$。则
$$
 \lim_{d\downarrow0}\limsup_{h\downarrow0}
  \left| E\left[H\int f(x)R'_{h,d}(x)V(\phi_{h,x})\,d^2x\right]-c_*\right|=0 .
                                                                    \tag{4}
$$
核对替换所需条件。权稿 (2)–(4) 的二次上盖仅用 (3) 的逐面可比性及固定 $h,d$ 的有界性。其 (5) 用 $\bar T'$ 只读半宽 $2d$ 的底面以分离孔外记录，故同样成立。固定整片稿 (6) 的固定档传递只需 $R'$ 读半宽 $d$ 内的面记录以及 $E[R'_{h,d}W_{\epsilon,r}]\le C$ 于 $r\gg d$，后一项由 (3) 和原权稿 (3)。其 (7) 对外环的求和只须 $R'$ 非负且 $S$ 可测，近环用 $\|R'\|_2\le C/\sigma(h,d)$，也由 (3) 给出。因此原稿的两次极限仍是 (4)。此处 $\phi$ 非负，保证被平均的权仍非负。

## 探针也去孔

可在**选择见证时**直接用 $H=(1-\Pi_S)H_0$，其中 $H_0$ 为固定有界 Lipschitz 磁柱。因为 $(1-\Pi_S)V(f)\ne0$，实有界 Lipschitz 磁柱在二次空间稠密，必可取此类 $H_0$ 并改号使 $c_*>0$。这份 $H$ 已有界，故 (4) 直接适用，无须在 (4) 内再变动它。

令 $b_x$ 为将 $H_0$ 中各枚磁窗切掉 $Q_{2Ch}(x)$ 后所得读数。由 $R'_{h,d}$ 为 $S$ 可测，
$$
  H R'_{h,d}(x)=(1-\Pi_S)(H_0 R'_{h,d}(x)).
$$
把 $H_0$ 换成 $b_x$ 后，对 (4) 左端期望的费用至多
$$
        C_{f,H_0}\, h^2 g(h)^2 .                                  \tag{5}
$$
确实由权稿 (1)、(3) 有 $\|R'\|_2\lesssim1/\sigma$，且 $\|R'\|_\infty$ 对固定 $h,d$ 有界。这里可用比二次上盖更简便的分离。在定义 $T'$ 时改用 $Q_{K_1 h}(x)$ 为内孔，$K_1$ 远大于 $4C$，(3)–(4) 都只改常数。仍只在 $H_0$ 内去掉 $Q_{2Ch}(x)$。两份支撑保持大固定倍率间隔，由相对混合，
$$
     \|R'_{h,d}(x)(H_0-b_x)\|_2
        \le C_{H_0}\,\sigma(h,d)^{-1} h^2g(h).
$$
用到 $|H_0-b_x|$ 受被切掉的有限个磁窗绝对值之和控制，后者只读小孔。$R'$ 只读大孔外。再用 $\|V(\phi_{h,x})\|_2\le C g(h)$ 及 $\sigma\gtrsim1$ 得 (5)。

固定足够小的 $d$ 使 (4) 中全部充分小的 $h$ 所给期望大于 $c_*/2$。对 $V(\phi_{h,x})$ 在相应圆盘标准实空间作最佳逼近，距离记 $\epsilon_h$，范数至多 $C g(h)$，距离和上盖都不随中心改变。按 (2) 用 $b=b_x R'_{h,d}(x)$，这份实读数只看 $Q_{2Ch}(x)$ 的补区。按 Cauchy 估去掉的 $\epsilon_h$，再用 (5)，得到
$$
    c_*/2\le C_{s,f,H_0,C}
           \frac{(h/s)^p g(h)+\epsilon_h}{\sigma(h,d)}+o(1).
$$
因 $p>1/2$，首项中含 $h^p$ 的部分趋零。固定 $d$ 后 $\sigma(h,d)$ 正好与 $\sqrt h\,g(h)$ 可比，证明 (1)。反向由 $V=\Delta\xi$ 和有界乘法的截断成立。

## 适用边界

这里需要 $F$ 属于圆盘代数自伴元作用真空得到的实闭包。对所有包含该圆盘的楔，分别落入楔代数的相应实闭包，并不提供 (2) 中的共同自伴纤维表示。质量滤波的反测见[复核记录](INDEX.md#楔实空间的复核)。也没有从 $V$ 与所有递增柱的配对非负，推断 $V$ 本身位于 t16v 的递增闭锥。
