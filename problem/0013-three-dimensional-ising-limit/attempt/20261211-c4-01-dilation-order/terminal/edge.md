# 变窗列首根附近的局部谱至多一维

本端 `ising-c4-01`。候选。使用[双窗矩阵 (4)–(5)][block]、[双流删图的逐项符号][delete]、t13s [近端融合 (1)][fusion]及[根删除方差式 (6)–(7)][simple]。本稿允许总方差、总质量、支撑直径及所有固定幂和同时趋于无穷，窗口本身不必有任何固定弱极限。只对观察到的一部分有局部能量要求。关键是在每个次数 $2k$ 各用一个 $L/(2k)$ 的减量，然后将删图压强的所有阶相加。

## 可观察的一部分

令 $Z_i$ 为实际切线，零场二点根 $g_i(1)$ 在正紧集内。$f_i$ 是非负有界紧支密度，$F_i(f_i)\le1$，其中 $F$ 指首个正根倒数。允许各个 $f_i$ 的振幅及支撑任意。固定紧盒 $D$，取 $0\le h_i\le f_i$ 支在 $D$。要求
$$
       V_i(f_i,h_i)\le C,\qquad
       \lim_{\eta\downarrow0}\limsup_i
           \iint_{|x-y|\le\eta} g_i(|x-y|)^2\,dh_i(x)\,df_i(y)=0 .
                                                                    \tag{1}
$$
$V_i$ 是零场二点配对。特别是 $h_i$ 有共同密度上盖即足够。确实按[球质量上盖][count]，$g_i(r) f_i(B_r(x))\lesssim1$，$h_i$ 同样。远于 $\eta$ 的二点势按二幂环求和至多 $C'g_i(\eta)$，无须对 $f_i$ 的远尾另加条件。局部密度有界时，对近处先积分 $h_i$ 槽，使用 $g_i(s)\lesssim s^{-\beta}$ 和 $\beta<3/4$，另一槽只用固定加大盒的质量上盖。

对每组非负方向 $w_i\le C_w h_i$，写 $p_i=-\log M_{Z_i}$，$M_Z(v)=E e^{iZ(v)}$。沿需要的子列取
$$
      Q_m(w)=\lim_{t\uparrow1}\lim_i
                \frac{(1-t)^m}{(m-1)!}
                          D^m p_i(t f_i)[w_i^m],\qquad m\ge1 .
                                                                    \tag{2}
$$
可对可数多个这种方向及其有限个有理正组合共同取列。下文证明
$$
    \boxed{\qquad Q_2(w)=Q_1(w)^2,\qquad
                Q_m(w)=Q_1(w)^m\quad(m\ge1),\qquad Q_1(h)\le1 .
         \qquad}                                                  \tag{3}
$$
最后一项取 $h=(h_i)$，一般方向有 $Q_1(w)\le C_w$。因而极化后这些局部方向上的极限高阶型都只有同一条线性响应的乘积。特别地，无论全窗首根附近同时出现多少根，局部有界密度的各部分在这些根上的一阶权合计至多一份。稍后给首两根随局部加量移动的版本。

## 压缩后的特征值

先对 $0\le w_i\le h_i$。用[双窗矩阵][block]的实稳定多项式近似，按 $w_i,f_i-w_i$ 两块，记对称矩阵为 $T_i$，第一块正交投影为 $P_i$。在该模型中两个角为 $t+z,t$ 的配分是
$$
                       \det(I-T_i(t I+z P_i)).
$$
可令 $\|T_i\|\le1+o_i(1)$ 且
$$
     \operatorname{Tr}(P_i T_i)=0,\qquad
     \operatorname{Tr}(P_i T_i^2 P_i)\le V_i(w_i,f_i)+o_i(1).
$$
因为第一式是角一次系数，第二式是一次径向、一次第一块角的混合二次系数。对每个固定 $i$ 可先将窗口按格胞取样、取自由耗尽、再用足够高次的多项式逼近。取对角列，使 $p_i$ 的所需固定阶导数在每个 $0\le t\le1-\epsilon$ 上的误差趋零。还可在矩阵上把 $T_i$ 除以 $\max(1,\|T_i\|)$ 令其范数至多一。这个改动对下面各个固定 $t<1$ 的局部导数趋零，因以下的迹上盖。若要保留某个逐项指定的射线及额外的固定精度，可在对角选取时同时做到。

对 $m\ge1$，矩阵导数在乘 $(1-t)^m/(m-1)!$ 后为
$$
       \operatorname{Tr}\left[
             (1-t)P_i T_i(I-tT_i)^{-1}P_i\right]^m .
$$
括号中算子为 $(1-t)P_i T_i P_i+tB_i(t)$，其中
$$
               B_i(t)=(1-t)P_i T_i^2(I-tT_i)^{-1}P_i\succeq0 .
$$
第一项本身迹为零，Hilbert–Schmidt 范数至多 $C\,(1-t)$。第二项中的 $B_i(t)$ 随 $t$ 按半正定序非增，有统一的迹上盖。只需对 $|\lambda|\le1$ 检查 $(1-t)/(1-t\lambda)$。对固定 $m\ge2$，展开混合乘积，对两个因子付二次范数、其它因子付算子范数，得第一项的全部影响为 $O_m(1-t)$。这些估计也使固定的闭内区间上各迹及各有序特征值有一致连续模。直接对有理 $t$ 和各阶导数先取子列即可。

取 $B_i(t)$ 的各个非增排列特征值和总迹的极限，再令 $t\uparrow1$。依次记为 $\gamma_j\ge0$ 及 $q$。则
$$
           Q_1(w)=q,\qquad \sum_j\gamma_j\le q,\qquad
           Q_m(w)=\sum_j\gamma_j^m\quad(m\ge2).
                                                                    \tag{4}
$$
确实第 $j$ 个特征值至多为迹除以 $j$，二次及以上各幂和可逐项取极限。每个 $\gamma_j\le1$，因 $B_i(t)$ 的算子范数至多一。对只满足 $w_i\le C_w h_i$ 的方向，先用 $w_i/C_w$，再将全部特征值和 $q$ 同乘 $C_w$。特别有 $Q_1(w)^2-Q_2(w)\ge0$，而 $Q_2(h)\le Q_1(h)$。这一步并未声称同一矩阵能同时表示三枚或更多任意方向，也未预先排除第一阶迹的损失。

## 大阶的对数平均

记 $S_{2k,i}(u)=\sum_j\lambda_{j,Z_i}(u)^{2k}$。令 $L>0$ 固定，$k_0$ 足够大使 $L C_w/(2k_0)\le1$。定义
$$
       A_{i,k}(w)=S_{2k,i}(f_i)
                     -S_{2k,i}\left(f_i-\frac{L}{2k}w_i\right),
                           \qquad k\ge k_0 .
$$
有
$$
 \boxed{\quad
 \liminf_{t\uparrow1}\liminf_i
  \frac{\sum_{k\ge k_0}t^{2k} A_{i,k}(w)/k}{\log(1/(1-t))}
       \ \ge\ L\left(q-\sum_j\gamma_j\right)
                          +\sum_j(1-e^{-L\gamma_j}).
       \quad}                                                     \tag{5}
$$
下极限均沿 (2) 的子列。为证，对任意固定的正偶数 $m_0$，用 $S_{2k}$ 各阶方向导数在正窗上非负，在 $f_i$ 处作至 $m_0$ 阶的负向 Taylor 展开。余项符号给
$$
       A_{i,k}(w)\ge\sum_{m=1}^{m_0}
              \frac{(-1)^{m+1}L^m}{m!}\,
                 \frac{D^m S_{2k,i}(f_i)[w_i^m]}{(2k)^m}.
$$
此处 $2k<m$ 的项为零。对每个固定 $m$，右侧相应的对数平均恰趋于 $Q_m(w)$。详细地，写
$$
     R_{i,m}(t)=t^m D^m p_i(tf_i)[w_i^m]
        =\sum_{k\ge1}\frac{t^{2k}}k D^m S_{2k,i}(f_i)[w_i^m].
$$
用积分算子 $\mathcal I A(t)=\int_0^t A(s)\,ds/s$ 作用 $m$ 次，就得到分母含 $(2k)^m$ 的级数。各固定 $i$ 由正根乘积和齐次 Taylor 公式成立。先取 $i$ 极限，$R_{i,m}$ 在零附近有统一的 $O_m(t^m)$ 上盖，且在任意闭内区间上一致有界，由矩阵迹估计得到。固定低阶系数亦一致有界，可由非负系数在 $t=1/2$ 的值上盖。因此可从 $k_0$ 开始，删去的有限项不影响末次对数系数。由 (2)，极限函数为
$$
                   (1-t)^{-m}\big[(m-1)!\,Q_m(w)+o(1)\big].
$$
逐次积分后为 $Q_m(w)\log(1/(1-t))+o(\log(1/(1-t)))$。这也包括 $Q_m=0$。最后送 $m_0\to\infty$，用 (4) 及 $\sum\gamma_j<\infty$ 得 (5)。

若 $Q_1(w)^2-Q_2(w)\ge c>0$，$Q_1(w)\le C$，则 (5) 右边对某个只依赖 $c,C$ 的固定 $L$ 至少为 $1+\xi$，$\xi>0$ 也可固定。确实 $1-e^{-x}\ge x/(1+x)$，把未被 $\gamma$ 承载的第一阶迹按零点另记，按权 $\gamma_j/q$ 和这枚缺失权使用 Jensen，得右边至少
$$
                          \frac{L q^2}{q+ L Q_2(w)}.
                                                                    \tag{6}
$$
可先取 $L>2C/c$。


## 任意两枚小端盒的删图费用

设 $a_i,b_i\le h_i$ 分别支在两个小盒，彼此有固定正距，且 $V_i(a_i,b_i)$ 有正下盖。取 $w_i\le C_w h_i$。在有限自由图上以 $a_i(x)b_i(y)G(x,y)$ 归一抽两个端点，再在 $xy,0$ 双电流下删去带端分量，记删域为 $D'$。下述式子可以先对固定 $i$ 作格胞、耗尽和格极限。令
$$
           K_{v}(a,b)=D_aD_b[-\log M](v),\qquad
           \Delta_{D'}p(v)=p_\Gamma(v)-p_{D'}(v)
$$
且在删站处把对应权置零。由[双流平方 (6)][simple]及 Jensen，
$$
        E_{D'}\Delta_{D'}p(tf_i)
                 \le \tfrac12\log\frac{K_{tf_i}(a_i,b_i)}
                                          {V_i(a_i,b_i)}
                 \le \log\frac1{1-t}+C_{a,b} .                    \tag{7}
$$
末式在格极限后成立，常数可依赖这两枚小盒及其正下盖。确实 $b_i\le f_i$，各 Taylor 系数非负，故 $K_{tf_i}(a_i,b_i)\le K_{tf_i}(a_i,f_i)\le C/(1-t)^2$，后一项由对[单腿正实部表示][odd]作一次径向导数和 (1) 得到。

另一方面，$\Delta_{D'}S_{2k}$ 的各系数非负，见[删图稿][delete]。用 $f_i-\frac{L}{2k}w_i\ge0$，得到
$$
 \begin{aligned}
     \Delta_{D'}S_{2k}(f_i)
       &\ge A_{i,k}(w)-\left[
            S_{2k,D'}(f_i)-S_{2k,D'}(f_i-\tfrac L{2k}w_i)\right]\\
       &\ge A_{i,k}(w)-\tfrac L2 V_{D'}(f_i,w_i)
                                      F_{D'}(f_i)^{2k-2}.
 \end{aligned}                                                     \tag{8}
$$
末行由正系数的切线上盖和单腿正实部表示。即
$\frac1k D S_{2k}(f_i)[w_i]\le V(f_i,w_i) F(f_i)^{2k-2}$，逐个删图适用。格上 $F_{D'}(f_i)\le F_\Gamma(f_i)$，后者在充分晚的格上至多 $1+o(1)$。对固定 $t<1$ 只须先取有限个次数传极限，余下的全图减删图项非负，所以不用在每个格上同时保证所有高次的近似精度。

设 $S_i(xy;zl)$ 是实现格上的近端分离率。按[删除方差式 (7)][simple]，条件在端点 $x,y$ 后，$E G_{D'}(z,l)=G(z,l) S_i(xy;zl)$，使用同一宿主二点。故若 $z$ 与 $x$ 在同一枚边长至多 $\delta$ 的宏观小盒内，而 $l$ 距 $x$ 超过 $\rho$，$y$ 距 $x$ 超过固定 $d_0>0$，其中 $\delta\ll\rho\ll d_0$，则
$$
                   S_i(xy;zl)\le C/(1+\log(\rho/\delta)).
$$
这是[近端融合 (1)][fusion]。两枚近端重合时分离率为零。固定格距时先取宿主充分大，固定试验所涉站表有限。另一端同理。若 $w_i$ 只在这两枚端盒上有权，便有
$$
     \limsup_i E_{D'} V_{D'}(f_i,w_i)
      \ \le\ \limsup_i\iint_{|z-l|\le 2\rho}
                                  g_i(|z-l|)^2\,dw_i(z)\,df_i(l)
            +\frac{C\limsup_i V_i(f_i,w_i)}{1+\log(\rho/\delta)} .  \tag{9}
$$
左侧表示在每个 $i$ 的格列上先取耗尽与格上极限的上极限。小盒的无关格点误差可用稍大邻域和固定窗二点传递消去。这里的上盖对端点选择一致，用不到任何给定端点的条件概率下盖。

## 提取两处有局部权重的端点

反设沿 (2) 所选子列，某个方向的 $Q_1^2-Q_2$ 严格正。将该方向除以一常数用作新的 $h_i$，仍满足 (1)，记
$$
            q=Q_1(h)>0,\qquad
            \mathcal D(h,h)=Q_1(h)^2-Q_2(h)=d>0 .
$$
以极化定义对称双线性型 $\mathcal D$。对 $h_i$ 的各个可测分块及有限组合取共同子列即可，以下只需可数表。对非负两槽，$Q_2$ 的极化非负，因 $K_{tf_i}$ 逐项非负。

取有限正测度
$$
             d\sigma_i(x)=dh_i(x)\int g_i(|x-y|)^2 df_i(y)
$$
的弱极限 $\sigma$。它无原子。事实上直径 $\rho$ 以下的近对角总量可由 (1) 先变小，远于 $\rho$ 的势至多 $C g_i(\rho)$，而 $h_i(B_s(x))\lesssim 1/g_i(s)$ 一致趋零。故可用固定的平移二分格，每条网面在 $\sigma$ 下都为零测。记 $h_{i,U}=h_i|_U$，$\sigma(U)=m_U$。对每个这样的盒，
$$
             0\le Q_1(h_U)\le C m_U .
$$
这是单腿正实部表示的上盖。选所有二分层和任意两盒的和为最初 (2) 的可数表。两个正 $m_U,m_V$ 的有理系数线性组合足够定义 $Q_2$ 的交叉项，所需实数归一比例也可事后加入该表取子列。若 $m_U=0$，则 $Q_1(h_U)=0$，在以下 $\mathcal D$ 的上盖中可略去。

对细格所有有序盒对求和，$\sum_{U,V}\mathcal D(h_U,h_V)=d$。每一项至多 $C m_U m_V$，故可先取 $d_0$ 充分小，使距离小于 $d_0$ 的全部盒对的贡献上盖小于 $d/4$，对一切充分细的格有效。再给定小 $\varepsilon>0$，选 $\rho\ll d_0$ 使 (1) 中 $2\rho$ 内的上极限小于 $\varepsilon^2$。沿子列，可令各个固定盒的这一近对角积分有极限。丢掉该量大于 $\varepsilon m_U$ 的盒，其 $m_U$ 之和至多 $\varepsilon$。令 $\varepsilon$ 足够小，涉及这些盒的有序盒对贡献上盖也小于 $d/4$。于是每个足够细层都有两盒 $U,V$，距离至少 $d_0$，$m_U,m_V>0$，并且
$$
          \mathcal D(h_U,h_V)\ge c_0 m_U m_V,\qquad c_0>0 .
$$
常数 $c_0$ 只依赖 $d$ 和 $\sigma$ 总质量。两盒的 $h_i$ 质量均有固定正下盖。以 $U$ 为例，$\sigma_i(U)$ 去掉近对角项仍有至少 $m_U/2$，而远势有固定上盖。因两盒在共同紧集内，$V_i(h_{i,U},h_{i,V})$ 亦有正下盖。它可随最后选中的两个盒变化。

现在取
$$
             a_i=h_{i,U},\qquad b_i=h_{i,V},\qquad
             w_i=a_i/m_U+b_i/m_V .
$$
由 (4) 对单盒的结果，$\mathcal D(w,w)\ge2c_0$，$Q_1(w)$ 有不依赖所选盒的共同上盖。先用 (6) 选出统一的 $L,\xi$。再按需取 $\varepsilon$ 小、$\rho$ 小和格边长 $\delta$ 小，使 (9) 右侧乘 $L/2$ 小于 $\xi/2$。此时 $\lim V_i(f_i,w_i)=2$，近对角项至多 $2\varepsilon$，所以选择可行。虽 $C_w,k_0$ 可依赖最后的两枚盒，但一旦选定就都固定。

将 (8) 从 $k_0$ 起乘 $t^{2k}/k$ 求和，先用有限和，按 (7)、(9) 取格极限，再取全和。因
$\sum_{k\ge k_0}t^{2k}/k\sim\log(1/(1-t))$，由 (5) 得
$$
    \liminf_{t\uparrow1}\liminf_i
       \frac{E_{D'}\Delta_{D'} p_i(tf_i)}{\log(1/(1-t))}
                                \ \ge\ 1+\xi/2 ,
$$
与 (7) 的上盖一矛盾。若左侧不另取删域的格极限，也可将 (7) 右侧直接代入 (8) 的有限和再取极限。故 $\mathcal D$ 在全部所需方向上为零。(4) 遂要求 $q=0$ 或恰有一个非零 $\gamma_1=q$，且第一阶无损失，得 (3)。

## 加大这一部分时的第二根

设 $F_i(f_i)\le1$，$s_i\downarrow0$，$h_i$ 满足 (1)。则
$$
                  \boxed{\qquad
               \lambda_{2,Z_i}(f_i+s_i h_i)\le1+o(s_i).
                         \qquad}                                   \tag{10}
$$
为证若沿子列 $\lambda_2\ge1+\eta s_i$，在 $h_i,f_i-h_i$ 的同一双窗近似中，取精度 $o(s_i)$。将 $T_i$ 略缩到范数至多一，仍有第二正特征值至少 $1+\eta s_i/2$，这里使用
$$
        (I+s_i P_i)^{1/2} T_i (I+s_i P_i)^{1/2}
$$
的特征值。由惯性，存在二维子空间 $E_i$，在其上
$$
        T_i\ \succeq\
             (1+\eta s_i/2)(I+s_i P_i)^{-1}.
$$
因此对 $E_i$ 的单位向量 $u$，有 $\|P_i u\|^2\ge c_\eta$ 且 $\langle u,(I-T_i)u\rangle\le C s_i$。固定 $0<\delta<1$，令 $L_i=\mathbf1_{[1-\delta,1]}(T_i)$，则 $\|(I-L_i)u\|^2\le C s_i/\delta$。所以 $P_i L_i$ 至少有两枚奇异值有固定正下盖。取任意 $t<1$ 并令 $\delta=(1-t)^2/4$，在上述区间上 $(1-t)\lambda^2/(1-t\lambda)$ 有统一正下盖，故 $B_i(t)$ 的第二特征值对充分大的 $i$ 也有共同正下盖。先取 $i$ 极限再令 $t\uparrow1$，与 (3)–(4) 矛盾。注意 (10) 无须预设第一枚根恰好在一，也没有要求 $s_i$ 与格距的比值。

[block]: ../rank/block.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[fusion]: ../../20261211-tangent-uniqueness/higher/fusion.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[count]: ../rank/count.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
