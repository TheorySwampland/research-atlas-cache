# 长棒的磁荷方差率每增宽一格都有精确阶数

## 1　严格的尺度比较

采用[原格长棒](edgeflowrod.md)、[连续读数](edgeflowread.md)、[逐厚度条件互信息](edgeflow.md)及其候选前提。原格长 $n$、正方横截面宽 $R$ 的棒记作 $U_{n,R}$，$L$ 是未乘 $g_R$ 的远磁荷。置
$$
        A_R=\lim_{n\to\infty}E L(U_{n,R})^2/n
                     =\ell_R/(R g_R^2).
$$
以下为纸面候选。对所有充分大的 $R$，
$$
              \boxed{\qquad
                   A_{R+1}-A_R\asymp\frac1{R^2g_R^2}.
                             \qquad}                               \tag{1}
$$
因此实际切线上的 $A_X(r)=\ell(\sigma_{\log r}X)/(rG_X(r))$ 满足
$$
             A_X(t)-A_X(s)\asymp
                   \int_s^t\frac{dr}{r^2 G_X(r)},\qquad 0<s<t.     \tag{2}
$$
特别沿全部实际轨道，$\log\ell(\sigma_v X)$ 是共同 Lipschitz 函数，且几乎处处
$$
         c\le\frac{d}{dv}\log\ell(\sigma_v X)-1
                       -\frac{d}{dv}\log G_X(e^v)\le C .
$$
这给出每一小段上的严格增长，仍带尺度权重，尚未判定第一项本身的符号。

## 2　远磁荷对侧面附近的响应

给定一份有限自旋图样 $M$，后验写 $\mu$。对未固定站 $z$ 置
$$
      d_z(M)=\lim_{|y|\to\infty}
              \frac{\Gamma_\mu(\sigma_z,\sigma_y)}{G(y)}
              =\Gamma_\mu(\sigma_z,L(M\cup\{z\})).
$$
存在性按远磁荷定义，且 $0\le d_z(M)\le C$。更一般地，任一半宽 $r$ 盒上有界读数 $f$，远相关比的绝对值至多 $C\operatorname{osc}(f)/g_r$。确实在 $f$ 和 $\sigma_y$ 周围各投影至半宽 $|y|_\infty/5$ 的壁，按[实场赔率](fielddisk.md)分别付 $C g_{|y|_\infty}/g_r,C g_{|y|_\infty}$。此法对任意旧图样一致，后文可沿第一轴令 $y\to\infty$。

设 $M$ 是原棒及其侧面上已读的若干站，原棒的两横向宽都在 $[R,R+1]$。取侧面一站 $i$，$H$ 为 $M$ 在其半宽 $2R$ 盒内的部分。沿该面外法向离 $i$ 距离 $KR$ 取中心，置边长 $R$ 的小立方 $J$。$K$ 是充分大的统一常数。对 $z\in J$ 有
$$
                       E[d_z(M)\mid H]\ge1/2                       \tag{3}
$$
逐 $H$ 图样成立，剩余站按真实条件律平均。系数不随棒长变化。

先证 $d_z(H)=1+O(g_{KR}/g_R)$。给定 $H$ 的某图样 $a$，令 $f_a=\mathbf1_a/P(a)-1$。由无场对称，
$$
  d_z(H)-1=\lim_y E[f_a\sigma_z\sigma_y]/G(y)
                                      -E[\sigma_z\mid a]L(a).
$$
首项把 $f_a,\sigma_z$ 投到各自距离 $KR/8$ 的壁，分别付 $C g_{KR}/g_R,C g_{KR}$。乘积再与 $\sigma_y$ 配对，按本节开头的远相关比上盖付 $C/g_{KR}$。次项前因子至多 $C g_{KR}^2/g_R$，后因子至多 $C/g_R$。这给所需估计。

再把 $M\setminus H$ 沿轴切成长度 $R$ 的块，逐块披露，每块可仅含部分站。第 $j$ 个轴向位置到 $z$ 的距离至少 $c(K+|j|)R$，以 $i$ 附近为零。给定当前图样后，读此块使 $\sigma_z$ 的条件均值变化至多 $C g_{(K+|j|)R}^2/g_R$，由同一两壁估计。使 $\sigma_y$ 的条件均值变化除以 $G(y)$ 后至多 $C/g_R$，同理对块的归一图样指示量使用实场赔率。由全协方差公式，$d_z$ 的期望变化量至多
$$
                    C(g_{(K+|j|)R}/g_R)^2 .
$$
每个有限棒先取远端极限。加总至多 $C K^{1-2\alpha}$，和初始误差一起取小，得 (3)。这一步不声称任意长的全正钉扎都有同一下盖。

## 3　加一张面

只加一个横向方向的一张面，另一宽度 $R$ 或 $R+1$，设 $n\ge10R$。记旧棒 $U$，新棒 $V$。按任意顺序逐站加入新面，站 $i$ 之前的已知图样为 $M$。因远磁荷是条件投影鞅，增量平方条件期望恰为
$$
                 d_i(M)^2/\operatorname{Var}_\mu\sigma_i.
$$
取 $r=\lfloor R/4096\rfloor$，令 $a_i$ 是 $\sigma_i$ 条件到其半宽 $r$ 盒壁的预测振幅。投影后用第 2 节远相关比上盖得 $d_i(M)\le C a_i/g_R$。分母由有限能离零。故按[逐层预算 (1)](edgeflowledger.md)覆盖 $O(n/R)$ 张方片，得到
$$
               E L(V)^2-E L(U)^2\le C n/(R^2 g_R^2).              \tag{4}
$$

下界按[逐厚度第 3 节](edgeflow.md)选择 $\gtrsim n/R$ 个沿轴互距至少 $3R$ 的小方片 $P$，边长 $c_1 R$，离面边缘至少 $R/4$。先逐片观察这些方片，$M$ 现指旧棒及此前整片，当前片一站也未给定。片中任一 $i$ 的 $a_i$ 只读 $H$，且
$$
          E a_i^2\ge c R^{-3},\qquad
           \Gamma_\mu(\sigma_i,\sigma_z/g_R)\ge c_K a_i
                                  \quad(z\in J).
$$
这里恰用逐厚度稿同一平壁振幅、[近壁响应](edgeflowgate.md)和清洁 Harnack，路径只沿外法向再进入 $J$，固定 $K$ 之后仅需固定步。令 $\bar d(M)$ 为 $J$ 上 $d_z(M)$ 的平均。逐图样有
$$
                     d_i(M)\ge c_K(a_i/g_R)\,\bar d(M)^2 .          \tag{5}
$$
为证之，把 $\sigma_i$ 投到半宽 $r$ 的壁，把 $\sigma_y$ 从外投到以 $i$ 为心、半宽 $4KR$ 的壁。两个壁预测均递增。前者振幅为 $a_i$，后者振幅至多 $C_K G(y)/g_R$，由第 2 节同一两壁估计对任意外包壁图样成立。投影保留相互截断相关，也保留与 $J$ 内各自旋的截断相关。对两预测减常数再除以上述振幅上盖，若 $a_i=0$ 则直接结束。应用[共同观测配对 (1)](edgeflowpair.md)，其 $P$ 至少为正常数乘 $J$ 上的
$\Gamma_\mu(\sigma_z,\sigma_y)/G(y)$ 平均。乘回两个振幅上盖，除以 $G(y)$ 再送 $y$ 至无穷即得 (5)。这里远端先投到**固定的大壁**，若只在 $y$ 附近作远端投影，配对下盖的平方会损失一个趋零量。

由 (3)、(5) 及条件 Jensen，$E d_i(M)^2\ge c E a_i^2/g_R^2$。当前片的中心化单站向量在 $\mu$ 下的 Gram 算子范数至多 $C$，由逐厚度稿 (8) 后的自由贴壁臂行和。故对远磁荷增量 $L(M\cup P)-L(M)$ 作一次 Bessel 估计即得
$$
        E_\mu (L(M\cup P)-L(M))^2\ge c\sum_{i\in P}d_i(M)^2.
$$
右边取平均后每片至少 $c/(R g_R^2)$。沿片相加得 (4) 的反向界。两张面依次加入，再除 $n$ 令其趋于无穷，证得 (1)。沿实现 $X$ 的原格列 $N$，从 $\lfloor sN\rfloor$ 到 $\lfloor tN\rfloor$ 加总 (1)，乘 $N g_N^2$，由磁二点收敛及[方差率极限](edgeflowread.md)得 (2)。最后用 $A_X(r)\asymp1/(r G_X(r))$ 及磁二点对数导数上盖，得到对 $\ell$ 的结论。
