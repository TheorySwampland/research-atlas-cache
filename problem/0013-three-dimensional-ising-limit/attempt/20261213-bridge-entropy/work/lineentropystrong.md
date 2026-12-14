# 真正磁直线在横向的传递指数严格大于一

## 1　结论

取题定三维临界格，最大范数格盒 $B_s=B_s(0)$，直线 $\ell=\mathbb Z e_1$。使用[双盒稿](lineentropytransfer.md)、[实场赔率第 2 节](fielddisk.md)、[磁滑动幂](lineentropyfield.md)的候选输入。以下为纸面候选，不假定 C、共形或任何伸缩固定性。

取 $1\le s\le R/4$。在开环带 $s<|x|_\infty<R$ 保留原耦合，给直线站加非负场
$$
                h_x\ge \frac{c_0}{s g_s}\quad (x\in\ell),
$$
环带内的离线站无场。$c_0>0$ 为任意固定数。允许场随站变化及正硬针。则存在 $\eta>0$，对任一内盒事件 $A$ 和外部 $\{|x|_\infty\ge R\}$ 事件 $B$，只要概率为正，
$$
 \boxed{\quad
 \left|\log\frac{\Pr(A\cap B)}{\Pr(A)\Pr(B)}\right|
                    \le C_{c_0}(s/R)^{1+\eta} .\quad}              \tag{1}
$$
两边区域允许各自附加任意实场、冻结、重新赋权，只要没有另加跨区相互作用。指数可统一。若把内外两侧各指定两份自旋表，则相应对数交叉比也有同阶界。标度 $s$ 是磁剂量开始达到一维物理阶的半径。严格超过一意味着将这一级沿长直线平铺再求和后仍留幂次。

证明分三步。先对全部内半径按逆距离加权，利用真正磁化的 GHS 预算控制一个远端自旋读数。再把两侧任意资料同化到这一读数，只留可以吸收的误差。最后用环带分隔把列和升级到幂次。

## 2　一个精确次乘量

选固定大整数 $K$，$s_m=s_0 K^m$，$g_m^\circ=g_{s_m}$，$m\ge0$。记
$$
             h_m=\frac{\theta}{s_m g_m^\circ},\qquad
             z_n=10s_n e_3 .
$$
由滑动下幂 $\beta<1$，可令 $h_{m+1}\le h_m/2$。$K$ 可先取得足够容纳下文的固定几何倍数，$\theta$ 后选小，$s_0$ 取充分大的整数。

对 $m<n$，令 $E(m,n)$ 为以下非负量的上确界
$$
           |\Gamma_\lambda(F,H)|,\qquad
   F,H\ge0,\quad E_\lambda F=E_\lambda H=1,\quad
   \operatorname{supp}F\subset B_{s_m},\quad
   \operatorname{supp}H\subset\{|x|_\infty\ge s_n\}.
$$
$\lambda$ 只在线上有场，非负且在 $B_{s_m}$ 外的整条线上至少为 $h_m$。暂取有限值。无限线背景的唯一性及极限由实场赔率的小盒远壁界得到。$E(m,n)$ 就是两个区域联合密度偏离一的上确界，按[实场赔率](fielddisk.md)有统一常数上盖。它也上盖任意有号读数的协方差绝对值除以各自一次绝对矩的积。

由最近邻分隔，对 $m<k<n$，
$$
                  E(m,n)\le E(m,k)E(k,n).                          \tag{2}
$$
确实给定中间整壁 $\partial B_{s_k}$，$F,H$ 条件独立，两个条件均值减一分别有右侧两因子作逐图样上盖。$\lambda$ 属于两次比较允许的场类，因 $h_k\le h_m$。没有把中间壁内外各自改成新的均匀模型。

## 3　真实磁化预算

写 $\Gamma_h$ 为整条直线上均匀场 $h$ 的协方差。置
$$
            T(m,n)=
        \frac{\Gamma_{h_m}(\sigma_0,\sigma_{z_n})}
                   {g_m^\circ g_n^\circ}.
$$
由 GHS 和沿线平移，
$$
            \sum_{m<n}\frac{s_n}{s_m}T(m,n)\le C/\theta .            \tag{3}
$$
为证之，用每个互离剂量段 $[h_m/2,h_m]$ 的 $z_n$ 磁化增量支付
$$
        \frac{h_m}{2}\sum_{|a|\le s_n}
                       \Gamma_{h_m}(\sigma_{a e_1},\sigma_{z_n}).
$$
可先只将这批站从 $h_m/2$ 加到 $h_m$，其余保持下端场。导数由 GHS 下盖，增量由 FKG 上盖于整条线的增量。由平移及[清洁 Harnack (4)](edgeflowgate.md)，每项可比于 $\Gamma_{h_m}(\sigma_0,\sigma_{z_n})$，只需在离线高度 $10s_n$ 处移动远端。全部增量之和至多 $C g_n^\circ$，因为 $z_n$ 周围有半径 $s_n$ 的无场盒，用全正边界上盖。代入定义即 (3)。

## 4　把两壁的任意读数变成一对清洁站

下证任给 $\epsilon>0$，$s_0$ 充分大且 $\theta$ 充分小时，有
$$
 E(m,n)\le C_\epsilon T(m,n)
             +\epsilon\big[E(m+1,n)+E(m,n-1)+E(m+1,n-1)\big],
                \qquad n\ge m+2 .                                 \tag{4}
$$
先把 $F,H$ 分别预测到半径 $2s_m$ 和 $\lfloor s_n/2\rfloor$ 的壁，再分别预测到 $3s_m$ 和 $\lfloor s_n/4\rfloor$ 的壁。两次保留协方差，第一对预测已由固定缓冲赔率逐图样有界。

在第二对壁上各留一份 $U,V$，删掉到直线距离小于各自尺度 $\delta$ 倍的两小帽。把第二次预测改为只读留下的部分。所得函数仍一致有界，且相对第二次完整预测的**绝对差**分别至多 $C\delta^\alpha$。因为给定留下的记录后，每小帽直径 $O(\delta)$ 倍尺度，到第一次预测的支撑仍有固定正比距离，按实场赔率依次揭开两帽即可。$s_0\delta$ 可取大。令 $E(k,k)=2$。设完整两预测为 $F',H'$，误差为 $f,g$，则
$$
 \Gamma(F',H')-\Gamma(F'-f,H'-g)
       =\Gamma(f,H)+\Gamma(F,g)-\Gamma(f,g).
$$
第一项内读数支于 $B_{s_{m+1}}$，第二项外读数支于 $B_{s_{n-1}}$ 外，第三项同时放宽两端。上式绝对值至多
$$
     C\delta^\alpha\big[E(m+1,n)+E(m,n-1)\big]
                        + C\delta^{2\alpha} E(m+1,n-1).             \tag{5}
$$
在 $n=m+2$ 时末项只用平凡常数。

余下协方差用[双盒联合版 (1)](lineentropytransfer.md)。$U,V$ 分别用 $O_\delta(1)$ 枚半径可比于各自尺度、倍盒仍无场的清洁盒覆盖。借两次[清洁 Harnack (4)](edgeflowgate.md)，在各自尺度的环带中避开直线，将两端分别移到 $w=3s_m e_3$ 和 $z_n$。两条路每步都有固定比例缓冲，常数可依赖 $\delta$。得到上盖
$$
             C_\delta\,
       \Gamma_\lambda(\sigma_w,\sigma_{z_n})/(g_m^\circ g_n^\circ).
                                                                    \tag{6}
$$

## 5　一段弱场的撤去费用

简写 $s=s_m$。取固定 $L$ 充分大使得清洁盒 $B_{Ls}$ 内能用 Harnack 比较 $w$ 和 $0$，$K$ 已选得远大于 $L$。由 GHS，(6) 的协方差上盖于只在 $B_{Ls}$ 外沿线加 $h_m$ 的协方差。在此新背景中用清洁 Harnack 将 $w$ 换为 $0$。再将 $B_{Ls}$ 内的线场从零补到 $h_m$。对任意中间场 $\xi$，每站 $i=a e_1$ 的代价由三累积量控制，
$$
 |\kappa_\xi(\sigma_0,\sigma_i,\sigma_{z_n})|
          \le C_L\,g_s\,g_{1\vee|a|}\,g_n^\circ E(m+1,n).           \tag{7}
$$
具体地，中心化前两枚自旋，在 $d=1\vee |a|$ 足够大时将它们分别预测到半径 $\lfloor d/8\rfloor$ 的互离壁，乘积至多 $C g_d^2$，有界 $d$ 用原乘积。它与远端的协方差即三累积量。再将此乘积预测到半径 $\lfloor 8Ls\rfloor$ 的壁，去常数，按[实场赔率第 2 节](fielddisk.md)中原接线臂 $C g_s/g_d$ 得 $C_L g_s g_d$，$d\asymp_L s$ 时直接用原界。远端中心化后预测到自己半径 $s_n$ 的壁付 $C g_n^\circ$。两份预测支撑分别在 $B_{s_{m+1}}$ 内和 $B_{s_n}$ 外，且 $\xi$ 在前者之外至少为 $h_{m+1}$，故得 (7)。

由于 $\sum_{|a|\le Ls}g_{1\vee |a|}\le C_L s g_s$，积分并除以 $g_s g_n^\circ$ 后只付 $C_L\theta E(m+1,n)$。先取 $\delta$ 使两帽误差足够小，再取 $\theta$ 吸收 $C_\delta C_L\theta$ 即得 (4)。此处使用了内外密度的**同一个**待估量，若只用无场的磁臂估计，撤场费用会在加权求和后发散。

## 6　列和到严格余幂

取 $\epsilon(2K+K^2)<1/2$，定义
$$
        M_n=\sum_{m=0}^n K^{n-m} E(m,n).
$$
对 (4) 乘 $K^{n-m}$ 再求和，用 (3) 及近对角常数得
$$
          M_n\le C+\epsilon K M_n
                     +\epsilon(K+K^2)M_{n-1}.
$$
归纳知 $\sup_n M_n\le C_*<\infty$。取整数 $N>2C_*+1$，当 $n-m>N$ 时，必有 $k\in[n-N,n-1]$ 使 $K^{n-k} E(k,n)\le1/2$。用 (2) 向前跳，直至距离至多 $N$，得
$$
           E(m,n)\le C K^{-(1+\eta)(n-m)},\qquad
                     \eta=\frac{\log 2}{N\log K}>0.               \tag{8}
$$

最后对一般 $s,R$，可取 $s_m\ge s$ 为依赖 $c_0$ 的固定倍数，使 $h_m\le c_0/(s g_s)$，并取 $s_n\le R$ 可比于 $R$，倍率不足时直接用固定缓冲赔率。只要两壁之间的线场满足假设，可在内、外自由延拓为允许的无限直线场。联合表的对数交叉比只由两壁间原规格决定，延拓后由 (8) 得到所需上盖，近距离用原实场赔率。对数交叉比上盖在两侧分别乘任何非负权后保持，按图样求和给 (1)。证毕。
