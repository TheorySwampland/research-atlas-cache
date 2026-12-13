# 高能初级态的自旋与两种奇偶

## 1　两张球面的谱分配

用[旋转热迹 (1)](twist.md)及其前提。群取 $\mathcal G=O(3)\times\{\pm1\}$，第二因子翻转磁场，积分用全群归一 Haar 测度。$\ell$ 为非负整数，$\pi=\pm1$ 是空间中心反演 $-I$ 的本征值，$\eta=\pm1$ 是磁翻号本征值。用 $\chi_{\ell,\pi,\eta}$ 表相应实特征标，$d_\ell=2\ell+1$。以下均**按多重态计数**，计向量数还需乘 $d_\ell$。

在不要求尺度律的任一实际磁切线上，记 $T_t$ 为从小球磁迹向大球磁迹作条件期望的算子，半径 $e^{-t},1$。置
$$
      B_t=T_t^*T_t,\qquad
      M_{\ell,\pi,\eta}(t)
                  =d_\ell^{-1}\operatorname{Tr}(\Pi_{\ell,\pi,\eta} B_t)
$$
其中 $\Pi$ 为对应等型投影。给定任意 $L<\infty$，$t\downarrow0$ 时有
$$
 \boxed{\quad
   \frac{M_{\ell,\pi,\eta}(t)}{d_\ell M_{0,+,+}(t)}=1+o_L(1)
             \quad(0\le\ell\le L/t),\qquad
   c t^9 Z_t\le M_{0,+,+}(t)\le o(t^3) Z_t .
 \quad}                                                            \tag{1}
$$
这里的 $Z_t=\operatorname{Tr} B_t$，常数及小量可一致于实际切线。特别固定自旋上四类奇偶在此加权下渐近等量。按向量计，所有 $\ell\le L/t$ 合起来只占 $o(1)$ 的比例。

证明。核的变量代换给 $\operatorname{Tr}(U_h B_t)=Z_t(h)$，取逆元对结果无影响。由特征标正交，
$$
          M_{\ell,\pi,\eta}(t)
                =\int_{\mathcal G}\chi_{\ell,\pi,\eta}(h) Z_t(h)\,dh .
$$
单位元附近半径 $r$ 的群球体积与 $r^3$ 可比，由旋转轴角参数或 Haar 密度即可。取 $r=t^3$ 得下盖。对每个固定 $\delta>0$，除去 $|\theta|<\delta t$、行列式正、磁符号正的部分，余量绝对值除以 $d_\ell$ 至多 $Z_t e^{-c_\delta/t^2}$。内部 $0<Z_t(h)\le Z_t$ 由亲和系数，故先送 $t$ 再送 $\delta$ 得标量上盖。内部的特征标除以 $d_\ell$ 是 $e^{ij\theta}$ 从 $j=-\ell$ 到 $\ell$ 的平均，距一至多 $C L^2\delta^2$。用正性积分得 (1)。最后对 $d_\ell^2$ 求和即得所述小占比。

## 2　单一尺度协变切线的初级谱

**只在本节起**附加这一条实际切线具有尺度律。按 t16w [共形提升](../../20261211-conformal-locality/ward/sum.md)、[径向传递 (1)–(3)](../../20261211-conformal-locality/radial/space.md)与[谱降阶 (2)](../../20261211-conformal-locality/choice/drift/spectrum.md)及其候选输入，记 $D$ 为径向能量，$P_i,K_i=P_i^*$ 为升、降一阶的平移与特殊共形生成元。此处 $K_i$ 与前页概率密度无关。定义
$$
  A_{\ell,\pi,\eta}(s)
     =\sum_d e^{-sd}\operatorname{mult}_{\ell,\pi,\eta}
                   \big(\ker(D-d)\cap\bigcap_i\ker K_i\big),
        \qquad Z(s)=\operatorname{Tr} e^{-sD}.
$$
真空计作初级态。令 $s\downarrow0$，则对任意固定 $L<\infty$，
$$
 \boxed{\begin{aligned}
   A_{\ell,\pi,\eta}(s)
     &=(1+o_L(1))\,d_\ell\,s^3 M_{0,+,+}(s/2)
                     &&(0\le\ell\le L/s),\\
   \log Z(s)&\asymp s^{-2},\\
   \log A_{\ell,\pi,\eta}(s)
     &=\log Z(s)+O_L(\log(1/s)).
 \end{aligned}}                                                     \tag{2}
$$
从而每个固定自旋及两种固定奇偶的初级多重态计数 $N_{\ell,\pi,\eta}(E)$ 满足
$$
         \boxed{\quad \log N_{\ell,\pi,\eta}(E)\asymp E^{2/3} .\quad} \tag{3}
$$
上、下盖还可一致于 $\ell\le L E^{1/3}$。不假设存在高温主系数。特别地，(3) 是关于局部共形初级态的陈述，剔除了平移后裔，也排除了单靠高自旋多重态解释此指数的可能。

### 球面空间的识别

径向传递使用球面 germ。该空间正是本页的磁迹空间。的确，球面 germ 包含于内外开区域的交，见径向传递稿。以球面上一点为极点，Möbius 变换把两区域换为两半空间。先在紧集上作此变换，再用穷尽，单点删除不改变体资料。故该交由[锐面分隔 (1)](../../20261211-tangent-uniqueness/fk/sharp.md)恰为整张平面磁迹。远离极点时对薄层光滑平均作换元，得到球面磁迹乘光滑正密度。两种薄层近似有相同的二次极限，因二点核在曲面局部可积，可先挖去小对角，所挖费用按[球帽稿第 2 节](cap.md)趋零。平面用有界片穷尽，球面上删一点也不影响线性迹。因此交资料由球面磁迹生成。反向，球面磁迹属于 germ，故三者相同。

按本场伸缩律归一后两球记录同分布，径向传递正是 $T_t=e^{-t D}$。于是 $Z_t(h)=\operatorname{Tr}(U_h e^{-2tD})$，$Z(s)=Z_{s/2}$，立即给 (2) 第二行。这一步不把非固定切线两球间的奇异值当作共形维数。

### 防止短多重态影响首项

直接用一个有限维复形。令 $V$ 为三维空间向量表示，磁翻号在其上平凡。对每个固定总能量 $a$，在次数 $k=0,1,2,3$ 取
$$
        C_k(a)=\ker(D-(a-k))\otimes\bigwedge^k V,\qquad
        \partial=\sum_i P_i\otimes\iota_i .
$$
$\iota_i$ 是缩并，伴随为外乘 $e_i\wedge$。空间复化，重数不变。$\partial$ 降次数，保持总能量和群作用，且平方为零。这里只在有限谱空间计算，伴随和交换式按谱降阶稿 (2)，平移彼此交换同样由其长度二的多项式逼近传递。零次谐空间正是初级空间。由外代数关系有
$$
      \partial^*\partial+\partial\partial^*
          =\sum_i P_i K_i\otimes I+
                      \sum_{ij}[K_j,P_i]\otimes(e_j\wedge)\iota_i .
$$
第一项非负。第二项是 $2k(a-k)$ 加旋转项。在总自旋 $\ell$ 上，第一因子中只用到自旋至多 $\ell+1$，因为各 $\bigwedge^k V$ 在 $SO(3)$ 下为标量或向量。因此旋转项范数至多 $C(1+\ell)$，可直接用三个转轴各自的权界。结论为所有 $k>0$ 的谐空间只能在 $a\le C'(1+\ell)$ 出现。无需分类零范数后裔，也不要求理论中只有有限种守恒流。

令 $q=e^{-s}$。每个有限复形的交错特征标等于谐空间的交错特征标。乘 $e^{-sa}$ 求和，按全群正交恢复多重态，得到
$$
 \begin{split}
 A_{\ell,\pi,\eta}(s)
   &=\int_{\mathcal G}
       \chi_{\ell,\pi,\eta}(h)\det(I-qg) Z_{s/2}(h)\,dh
                               +\mathcal R_{\ell,\pi,\eta}(s),\\
 |\mathcal R_{\ell,\pi,\eta}(s)|
   &\le C \exp(C(1+\ell)^{2/3}).                                  \tag{4}
 \end{split}
$$
事实上全部 $D\le E$ 态数至多 $e^{uE} Z(u)$，取 $u=(1+E)^{-1/3}$ 后用 (2) 第二行，支付全部可能的正次数谐空间。交错求和绝对收敛。

### 恢复多重态数

行列式在全群非负。恒等附近有
$$
 \det(I-qg)=(1-q)\big((1-q)^2+2q(1-\cos\theta)\big).
$$
在 $|\theta|\le\delta s$ 内除以 $s^3$ 为 $1+O(s+\delta^2)$，归一特征标为 $1+O(L^2\delta^2)$。其余部分的积分除以 $d_\ell$ 至多 $8 Z(s)e^{-c_\delta/s^2}$。与 $s^3 M_{0,+,+}(s/2)\ge c s^{12}Z(s)$ 比较，连同 (4) 的误差均可舍去。先送 $s$ 再送 $\delta$，得 (2) 其余两行。这里奇偶投影需要反演和翻号的指数上盖。只控制 $SO(3)$ 旋转不足以得到四种奇偶的结论。

(3) 的上盖已在 (4) 的证明给出。为下盖，取 $s=B E^{-1/3}$，常数 $B$ 充分大。能量 $>E$ 的贡献至多 $e^{-sE/2}Z(s/2)\le e^{-c E^{2/3}}$。若 $\ell\le L E^{1/3}$，用 (2) 中常数 $BL$ 的版本，余下贡献至少 $\exp(c' E^{2/3})$。因每项权至多一，得下盖。这里的精确比例是带 Boltzmann 权的比例，未声称对锐截止计数也有相同比例。

## 3　对唯一性问题的边界

第一节在任意切线上已经有群分解。第二节用到固定切线将两张球面按同一时间生成元接续，这恰是仍需解决的尺度问题之一。即使在固定点，(3) 的两种偶性均为正的标量计数也没有规定**低能量**的孤立谱点，尤其未排除 $d=3$ 的态。用高温估计强行推回这一级会漏掉 (4) 的有限能量余项。关于已能选择所有固定切线的情形，仍用 07 [入口](../../20261211-ising-c4-07-radial-comparison/ATTEMPT.md)所列候选链。
