# 薄带与远域的量子互信息

本页采用 t13s [片迹的两个条件比较](../../20261211-tangent-uniqueness/fk/subplane.md)，令 $a>1/2$ 为其中的磁上幂。另用 t13v 的[乘积态支配 (10)](../../20261211-ising-kac-fold/modular/split.md)、[扩大到全交换子](../../20261211-ising-kac-fold/modular/factor.md)。先在连续实际切线上叙述。原格版本见末段。这里控制的是无条件量子互信息。

## 结论

零时圆盘 $D_R$ 内取总长 $O(R)$、分量数有界的有限条可求长曲线，令 $U$ 在它们的 $w$ 邻域内且在 $D_R$ 内，$0<w\le R$。曲线的弧长参数可用于覆盖，无需有界曲率。取 $S=(1+c)R$，$c>0$ 固定。对于由局部面乘法和重采样生成的 $\mathcal M$，有
$$
 \boxed{\displaystyle
       I\big(\mathcal M(U):\mathcal M(D_S)'\big)
                    \le C_c(w/R)^\eta,\qquad \eta>0 .}             \tag{1}
$$
先令 $U$ 为有限多边形并即可，取内核穷尽后也可用于同一带内的开区。常数依赖总长倍数、分量数上界及候选输入。它对一枚完整的圆环带同样适用。另可把外侧换为任意在分开的外部代数中的子网。

## 两个条件化尺度

写 $t=w/R$，先取充分小的 $t$。选
$$
        0<\gamma_2<\gamma_1<1-\frac1{2a},\qquad
        l=Rt^{\gamma_1},\qquad m=Rt^{\gamma_2}.
$$
记 $u$ 为 $U$ 内记录，$e$ 是直到离相应曲线约 $l$ 的缓冲中去掉 $u$ 后的记录，$z$ 是继续到约 $m$ 的缓冲。缓冲可用有限正方网格，分别包住 $l,m$ 邻带并含在各自二倍宽内。再取 $S_0=(R+S)/2$，$v$ 为 $D_{S_0}$ 外的记录，$f$ 为 $D_{S_0}$ 内剩余的记录。于是 $u,e,z,f,v$ 给整平面记录。无须假设中间记录彼此独立。

对条件化的经典量，有
$$
 \begin{aligned}
 I(u:zfv\mid e) &\le C(R/w)(w/l)^{2a},\\
 I(uez:v\mid f) &\le C_c(m/R)^{2a-1},\\
 I(e:f) &\le C_c(R/l)(l/m)^{2a}.
 \end{aligned}                                                       \tag{2}
$$
最后一式还要选择 $\gamma_2<\gamma_1(1-1/(2a))$，下文均如此取。证明是把第一组按曲线的弧长以相应尺度 $w,m,l$ 分段，分别只需 $O(R/w),O(R/m),O(R/l)$ 个有界倍径的格片。对每片将此前各片再给定，条件赔率的对数有上界 $C$ 乘直径与分离距离之比的 $a$ 次幂，由条件卡方上界取得平方增益。分离距离分别至少为 $c_1l,c_2R,c_3m$，各组证毕。圆形外缘和不规则开片的条件化按 t13v 的 [分片密度比较](../../20261211-ising-kac-fold/modular/split.md#分开的两层壳) 内部穷尽，或直接以有限网格选取 $S_0$ 附近的多边形边缘，在它内外均留固定倍 $R$ 的余量。

## 在两个因子上作向量比较

给定中间资料 $b=(e,z,f)$，记
$$
    \nu_e=\pi(du\mid e),\quad \rho_f=\pi(dv\mid f),\quad
    \psi_b=\sqrt{\frac{d\pi(du,dv\mid b)}{d(\nu_e\otimes\rho_f)}} .
$$
各固定参数下由分离比较具有正双向密度，不要求界对 $t\downarrow0$ 一致。按 [t13v 乘积表示 (3)](../../20261211-ising-kac-fold/modular/split.md#扩大两个代数) 及[交换子法 (2)](../../20261211-ising-kac-fold/modular/factor.md#交换子局部化)，真空在两侧的联合态可用 $L^2(\nu_e)\otimes L^2(\rho_f)$ 上的单位向量 $\psi_b$ 平均表示。内侧算子仅依赖 $e$ 并作用于首因子，外侧仅依赖 $f$ 并作用于第二因子。后者成立是因为 $w_0=(u,e,z)$、$f$ 的全部乘法及以 $w_0$ 为更新域、再并 $f$ 为参考域的重采样都在 $\mathcal M(D_S)$。这些纤维表示亦适用于联合代数中的所有范数一算子。内外参考空间的底测度彼此等价于边际乘积，由 $e,f$ 的正距比较。

由平方 Hellinger 距离受相对熵控制，
$$
 \begin{aligned}
 E_b\|\psi_b-1\otimes1\|_2^2
     &\le E_b D\big(\pi(du,dv\mid b)\Vert\nu_e\otimes\rho_f\big)\\
     &=I(u:zf\mid e)+I(v:uez\mid f).
 \end{aligned}                                                       \tag{3}
$$
这一步是在两个**正向量态**间比较。将 $\psi_b$ 换成 $1\otimes1$ 对联合态范数的误差至多两倍 (3) 的平方根，再将 $e,f$ 的联合边际换成它们的独立积，由 Pinsker 上盖支付 $\sqrt{2I(e:f)}$。得到的态为乘积态。改回真实边际乘积只须把已有态范数误差乘三。因而
$$
   \|\omega-\omega_{\rm in}\otimes\omega_{\rm out}\|
       \le C_c t^\delta,\qquad
  2\delta=\min\{2a(1-\gamma_1)-1,\,
                 (2a-1)\gamma_2,\,
                 2a(\gamma_1-\gamma_2)-\gamma_1\}>0 .             \tag{4}
$$

## 升到量子互信息

另在宏观圆盘 $D_R\Subset D_S$ 上使用乘积支配，再限制到本页两代数之间。有与 $t$ 无关的 $C'_c$ 和正规态 $\sigma,\tau$ 使
$$
                   \omega\le C'_c\,\sigma\otimes\tau.
$$
这次分解和 (3) 不必采用同一参考测度。按 [t13v 远距稿 (7)](../../20261211-ising-kac-fold/modular/decay.md) 的维数无关估计，或 [orbit 的 (9)](../orbit/information.md)，(4) 给
$$
       I(\mathcal M(U):\mathcal M(D_S)')
               \le C_c t^\delta\log(e/t).
$$
特别地可取任意 $0<\eta<\delta$ 得 (1)。对不小的 $t$ 直接用宏观乘积支配。

在[原格平方根态](plane.md#原格的输入)中，曲线宽度 $w\ge1$ 以格距计，内端可用全部相应格站因子，外端为全部远格站因子。上述 (2) 由固定实场赔率原格式给出。平方根变换是有限更新的条件概率平方根分解。宏观乘积支配按[原格两壳](plane.md#原格的输入) 在自由有限盒取、再限制到所选有限两端并取极限。所得 (1) 在 $R\ge100/c$ 时同样成立。这里没有覆盖两片无界长带的联合上界，或中间薄带作为量子条件的估计。
