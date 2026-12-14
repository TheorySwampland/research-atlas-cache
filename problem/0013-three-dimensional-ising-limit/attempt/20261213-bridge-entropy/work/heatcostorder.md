# 以正磁场盖过另一尺度，至少需要多少相对熵

## 1　可以得到相同量级的上下界

用[相位估计稿第 2 节](heatcost.md)、[临界磁尾 (4)–(5)](eftmotiontail.md)及所引候选输入。不要求简单中心。先取任意真正周期轨道 $X_t$，最小时期 $P$，用纯幂磁单位
$X_t(x)=e^{dt}X_0(e^t x)$，$t$ 按模 $P$ 读。$\Delta$ 为圆周上 $t,u$ 的最短距离。以下为纸面候选。

存在有限个实光滑紧支窗 $w_1,\ldots,w_J$、一枚光滑紧支概率窗 $\chi\ge0$ 和一枚固定非负光滑紧支磁窗 $f$，作如下测试。记 $w_{j,r,y}(z)=r^{-3}w_j((z-y)/r)$，$r$ 很小，
$$
   C_{j,r}(\xi)=\int\chi(y)\cos(r^d\xi(w_{j,r,y}))\,dy,\qquad
   V_{j,r}^\pm(\xi)=r^d \xi(f)\pm C_{j,r}(\xi).
$$
每一枚 $V^\pm$ 都是**递增**磁读数。记 $\mu_t$ 为 $X_t$ 的律，$\nu$ 为任一同时满足
$$
       E_\nu V^\pm_{j,r}\ge
         \max(E_{\mu_t}V^\pm_{j,r},\,E_{\mu_u}V^\pm_{j,r})
                   \qquad(1\le j\le J,\ \text{两种符号})             \tag{1}
$$
的概率。只要求这些期望存在。若 $\nu$ 是给 $\mu_t$ 加正磁场得到的重权，则第一份比较自动成立，因为 FKG；只需另外盖过 $\mu_u$。有
$$
 \boxed{\quad
  E_\nu \xi(f)\ \ge c r^{-d}\Delta,\qquad
  \operatorname{Ent}(\nu\mid\mu_t)\ \ge\
                c r^{-3}\Delta^{3/d}
                  \quad\text{当 } r^{-d}\Delta\ge C .
 \quad}                                                          \tag{2}
$$
若只允许真实线性正源 $e^{\lambda\xi(f)}$，还须
$$
         \lambda\ge c r^{d-3}\Delta^{(3-d)/d}.
                                                                  \tag{3}
$$
对**这一有限组递增测试**，总可取某个 $\lambda\le C r^{d-3}$ 使 (1) 成立，且相对熵至多 $C r^{-3}$。所以固定两相位不等时，最小相对熵与分辨率 $r$ 的体元数同阶，线性试验也已达到此阶。上盖不声称对全部递增测试有共同随机序。

选[相位估计稿第 2 节](heatcost.md)的嵌入 $a_j(t)=E\cos(X_t(w_j))$。紧致且导数处处非零说明
$\max_j |a_j(v)-a_j(v')|\ge c\,\operatorname{dist}(v,v')$，先看局部，再用分点。取 $f$ 逐点大于等于所有
$\int\chi(y)|w_{j,r,y}|dy$，用共同紧支撑和一致上盖即可。故对任一非负分布加量，线性项的增加都压住余弦项的绝对变化，证明递增性。FKG 对这里的连续场读数也可先在原格双正源上使用递增性再取极限。由纯幂换元，
$$
     E_{\mu_t}C_{j,r}=a_j(t+\log r).
$$
把 (1) 两个符号相加，$\nu$ 下的未知余弦项精确消失，得
$2r^d E_\nu\xi(f)\ge |a_j(t+\log r)-a_j(u+\log r)|$。取最大给第一式。

令 $B(\lambda)=\log E_{\mu_t}\exp(\lambda\xi(f))$，$B'(\lambda_s)=s$。按磁尾稿，$\lambda_s\asymp s^{3/d-1}$ 对大 $s$ 及所有相位一致，因为 $g_{X_t}(l)\asymp l^{-d}$。相对熵的变分下界给
$$
   \operatorname{Ent}(\nu\mid\mu_t)\ge
        \sup_{\lambda\ge0}(\lambda s-B(\lambda))
               =\int_0^s\lambda_v\,dv\asymp s^{3/d},
                \qquad s=c r^{-d}\Delta\gg1.
$$
这也给 (3)。反之以 $s=3r^{-d}$ 作线性磁倾斜时，第一项的期望为三，充分盖过所有余弦差，熵由上式的共轭在取等点给出。证毕。

## 2　任意耦合都要在短距支付的二次量

用同一组 $w_j,\chi$。对 $(\mu_t,\mu_u)$ 的**任意耦合** $(\xi,\zeta)$，以 $r_l=2^{-l}$ 记。几乎必然
$$
   \liminf_{l\to\infty} r_l^{2d}
     \sum_{j=1}^J\int\chi(y)
      |(\xi-\zeta)(w_{j,r_l,y})|^2dy\ \ge\ c\Delta^2.               \tag{4}
$$
确实按[相位估计稿第 2 节](heatcost.md)的两团方差上盖，
$C_{j,r_l}-E C_{j,r_l}\to0$ 几乎必然，因方差按二幂可和。两边各自在满测事件上成立，任意耦合仍如此。应用嵌入下界、余弦的一次 Lipschitz 界及 Cauchy 即得。这里用全部二幂，没有要求二幂与周期共度。

(4) 中的差即使再加上任意随机局部有限有号测度 $\omega$，甚至让 $\omega$ 依赖于两份样本，该下界仍然成立。证明只须先在一次范数中扣去
$$
      r_l^d\int\chi(y)|\omega(w_{j,r_l,y})|dy
                    \le C r_l^d |\omega|(K)\longrightarrow0
$$
再用 Cauchy，$K$ 是覆盖所有支撑的固定紧集。也可以再加任意 $H^{-d}_{\rm loc}$ 的随机分布。事实上对每个内部截断后的 $\eta\in H^{-d}$，由 Plancherel，
$$
 \sum_{l\ge1}r_l^{2d}\int\chi(y)|\eta(w_{j,r_l,y})|^2dy
                  \le C\|\eta\|_{H^{-d}}^2.
$$
因为 $\sum_l r_l^{2d}|\widehat w_j(r_l p)|^2\lesssim (1+|p|)^{-2d}$，低端用几何和，高端用快速下降。故若 $\Delta>0$，任何上述耦合都几乎必然不能使两份场之差落在局部有限有号测度与 $H^{-d}_{\rm loc}$ 的和空间，且截到第 $n$ 档的左侧平方和至少有线性于 $n$ 的增长。通过预先把 $\chi$ 支在任意给定开球内，再取可数球基，该断言同时适用于所有开球。这给出定量短距下界，即便两相位的真空二点完全相同。

## 3　怎样包括不复归的稀疏运动

返回任意实际切线，按单位距离磁二点一归一，伸缩记 $\sigma_t$。若存在 $X$ 和一个时间差 $s$ 使 $\sigma_s X\ne X$，则可选有限张固定窗 $w_j$、同一 $\chi,f$ 及某个 $c>0$，使每个充分小的 $r$ 都有一对实际切线 $Y,\sigma_s Y$，在 (1) 的同类测试上需要相对熵至少 $c r^{-3}$。测试中的 $r^d$ 统一换成 $1/g_Y(r)$，不许分别按两条切线改测试。线性正源的相对熵上盖仍为 $C r^{-3}$。

取 $Y=\sigma_{-\log r}X$。对 $\sigma_s Y$ 应用同一 $1/g_Y(r)$ 定标，短窗律便是 $\sigma_s X$ 乘
$$
              c_r=\frac{g_{\sigma_s Y}(r)}{g_Y(r)}
                   =\frac{g_X(e^s)}{g_Y(e^s)}.
$$
$c_r$ 落在固定正紧区间。$X$ 与 $c'\sigma_s X$ 在该区间中任何 $c'$ 都不同，因单位距离归一排除 $c'\ne1$ 的相等。因此一般只保证**有限张**固定窗可同时检出共同正间隙，用特征函数分点再作有限覆盖即可。也可以只取一张窗，允许按 $r$ 在这张有限表中选取。依第 1 节的方法得 $E_\nu \xi(f)\ge c g_Y(r)$。由[磁尾 (5)](eftmotiontail.md)及滑动界，$s'=c g_Y(r)$ 时
$\lambda_{s'/2}\asymp r^{-3}/s'$，故共轭下界 $(s'/2)\lambda_{s'/2}\gtrsim r^{-3}$。取 $s'=3g_Y(r)$ 给上界。这里的 $Y$ 随 $r$ 移动，正好保留不会出现在任何移动遍历概率里的那种偏离。

所以若能在所有实际切线上，对任意固定有限表、两个不共度的预置伸缩时间，统一用 $o(r^{-3})$ 的熵代价作这种共同上界，就足以使所有切线固定，再接[端点判据](pwavesign.md)所引的选择输入。没有从 FKG 推出该估计，FKG 直接控制的是同一尺度上的那一半比较。
