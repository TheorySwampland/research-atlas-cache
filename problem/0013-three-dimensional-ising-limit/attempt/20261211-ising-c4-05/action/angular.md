# 单磁角频率的算子强平均

**ising-05，条件证明。** 使用本端[角频率 (1)–(9)](../boost/spin.md)、[同一推进强极限 (1)](../boost/strong.md)及其输入。固定一条实际磁切线。保留 $\rho$ 为任意真实磁质量测度，$\mathcal L=L^2(\rho)$，$J:\mathcal L\to\mathscr K$ 为单磁内部等距，$W_r:\mathcal L\to\mathcal H_0$ 为单点能量等距。令 $N$ 是标记原点旋转的整数角动量，即 $\mathcal R_\theta=e^{i\theta N}$。

## 结论

对有界连续 $\chi:\mathbb R\to\mathbb C$，定义两个压缩
$$
       M_r(\chi)=W_r^*\chi(N/r)W_r,\qquad
       M(\chi)=J^*\mu(\chi)J .
$$
取任意非负紧支光滑密度 $\alpha$ 在 $(0,\infty)$ 上。则
$$
  \boxed{\quad
        \lim_{R\to\infty}
            \int \alpha(s)\|(M_{Rs}(\chi)-M(\chi))f\|_{\mathcal L}^2\,ds
                         =0\qquad (f\in\mathcal L).
  \quad}                                                             \tag{1}
$$
特别质量空间中的**有限个压缩的乘积**也有同一强平均极限。相邻两权间保留单磁投影，故一般是 $M(\chi_1)M(\chi_2)$，不直接化成 $M(\chi_1\chi_2)$。

还有一枚相对长度趋满的好半径集 $E\subset(1,\infty)$，即 $|[R,2R]\setminus E|=o(R)$，使得
$$
             M_r(\chi)\ \longrightarrow\ M(\chi)
                \quad\text{强收敛，}\quad r\to\infty,\ r\in E ,
                                                                    \tag{2}
$$
对**全部**有界连续 $\chi$ 及其每个固定有限乘积同时成立。特别对任意给定 $R_n\to\infty$ 可选 $r_n/R_n\to1$，在该序列上不需平均。下文不把弱测度收敛直接用于无界二次矩。

## 用单磁投影保留输出向量

将物理单磁空间的波函数用光动量 $b$、横动量 $k$ 和质量 $m$ 表示，测度为 $db\,dk\,d\rho/b$。转入 $\mathcal L$ 值的普通 $dn\,dk$ 空间，取酉映射
$$
        (\mathcal U \phi)(n,k,m)
            = E_{n,k,m}^{-1/2}
               \phi((E_{n,k,m}+n)/\sqrt2,k,m),
         \quad E_{n,k,m}=(n^2+k^2+m^2)^{1/2}.
$$
这里 $dn/E_{n,k,m}=db/b$。按角频率稿 (3)，$I=D A^{-1/2}$ 在此表示下正是逐 $(n,k)$ 乘等距 $W(n,k)$ 后作逆位置 Fourier 变换，因 $A^{-1/2}$ 已交给 $\mathcal U$ 的质量因子。记 $\Pi_{\rm m}$ 为物理空间的单磁投影。在此表示中
$$
  (\mathcal U\Pi_{\rm m}Q_{e^{ity}}\Pi_{\rm m}\phi)(n,k)
       =W(n,k)^* W(n,k-t)(\mathcal U\phi)(n,k-t) .
                                                                    \tag{3}
$$
式 (3) 对所有单磁输入成立。$e^{ity}$ 的物理位置乘法在第二槽是 $k\mapsto k-t$。推前后的 $\Pi_{\rm m}$ 都与 $B_\epsilon$ 对易。光面上 $e^{itY}$ 有同一横向移位，故 $\Pi_{\rm m}G_{e^{ity}}\Pi_{\rm m}$ 的剩余质量作用为 $M(e^{itz})$。

取 $\phi=h(b)h_0(k)f(m)$，其中 $h,h_0$ 光滑紧支，$h$ 支在严格正轴，$\|h_0\|_2=1$。$R=1/(\sqrt2\epsilon)$，$H(s)=s^{-1/2}h(s)$ 在正轴外补零。则
$$
          \mathcal U B_\epsilon^*\phi
             =R^{-1/2} H(n/R)h_0(k)f+o_{L^2}(1) .
                                                                    \tag{4}
$$
对于有界紧支质量窗，$h$ 的自变量是 $(E_{n,k,m}+n)/(2R)$，与 $n/R$ 相差 $O(R^{-2})$，且 $E_{n,k,m}/n=1+O(R^{-2})$。利用两边的等距延拓至一般 $f$。尤其对于 $M(e^{itz})f$ 也成立，尽管该向量未必保持原质量段。

在[推进强极限 (1)](../boost/strong.md)两端投到单磁空间，乘回 $\mathcal U B_\epsilon^*$，再用 (3)–(4)，得
$$
 \int\frac{dn\,dk}{R}|H(n/R)h_0(k-t)|^2
       \|W(n,k)^*W(n,k-t)f-M(e^{itz})f\|^2
                         \longrightarrow0 .                         \tag{5}
$$
这一行需要强极限，标量期望的收敛并未保持输出质量尾。

## 两个径向参数

在 (5) 中令 $r=\sqrt{n^2+k^2}$，$n>0$。左侧的等距变为 $\mathcal R_{\arcsin(k/r)}W_r$，$dn/dr=1+O(R^{-2})$，权 $H(n/R)$ 换成 $H(r/R)$ 的误差同阶。右侧等距在带权二次空间可替换为
$$
       W(n,k-t) f=
              \mathcal R_{(k-t)/r}W_r f+o(1).
                                                                    \tag{6}
$$
具体地按[角频率稿 (7)–(9)](../boost/spin.md)，对
$R^{-1/2}H(n/R)h_0(k-t)W(n,k-t)f$
先沿 $n$ 以固定光滑紧支概率核卷积，再令 $n=\sqrt{r^2-k^2}$。换点与 $r$ 相差 $O(R^{-1})$，中间映射的 Jacobian 有统一正界，故可换回 $r$，再去卷积。随后对 $W(r,k-t)f$ 应用该稿 (9)，正是 (6)。左侧伴随等距的范数至多一，因此右侧误差经它作用仍趋零。此处只更换右侧，不能以位置侧平移界直接推出左侧伴随在整个单位球上一致连续。

合并转角后指数角度为 $-t/r+O(R^{-3})$。先限 $|j|\le L R$，再由该稿 (8) 对输入 $W_r f$ 去尾，误差在相同二次空间趋零。所以 (5) 得
$$
    \int |H(s)|^2\|
       (W_{Rs}^* e^{-itN/(Rs)}W_{Rs}-M(e^{itz}))f\|^2 ds\to0 .
$$
因旋转反射的对称性，$W_r^*e^{-itN/r}W_r=W_r^*e^{itN/r}W_r$，先看对角元再极化即可。取 $H$ 在 $\alpha$ 的紧支上为一，即证 (1) 对每枚特征函数成立。

## 一般窗及同一组好半径

对紧支光滑函数用绝对可积 Fourier 反演与支配收敛，再按一致逼近得到 $C_0(\mathbb R)$。对一般有界连续函数，乘 $0\le\eta_L\le1$ 的紧支截断，$\eta_L$ 在 $[-L,L]$ 上为一。因
$$
      \|M_r((1-\eta_L)\chi)f\|^2
           \le\|\chi\|_\infty^2\langle f,M_r(1-\eta_L)f\rangle ,
$$
右侧平均收敛到相应的 $M$，再令 $L\to\infty$ 即可。有限乘积用逐因子替换，尚未替换的因子一致有界，已替换的右侧输入是固定向量。

取 $\mathcal L$ 的可数稠密集与 $C_0$ 的一致稠密集。对每个正整数 $j$，将它们组成的前 $j$ 对在 $[2^n,2^{n+1}]$ 上范数误差超过 $1/j$ 的并集记为坏集。由 (1) 及 Chebyshev，其长度为 $o_j(2^n)$。可让 $j=j(n)$ 足够慢地趋于无穷，仍有相对坏集长度趋零。去掉这些坏集和未定义半径得 $E$。沿 $E$ 强收敛先对全部 $C_0$，再按上述截断法延至 $C_b$，因为总测度为恒等，收敛可同时对每个输入使用。任意 $[R,2R]$ 至多跨两相邻二幂档，即得 (2)。

## 与长度下界的距离

对 $f$ 为偶 Schwartz 窗，既有的截锥二阶矩给
$$
  \lim_{L\to\infty}\lim_{\substack{r\to\infty\\r\in E}}
      \langle f,M_r(\min(z^2,L^2))f\rangle=\|\Lambda J f\|^2 .
$$
新结论还可在两份有界截断的长度测试间保留单磁压缩并求其输出范数。尚未证明右侧至少是 $\int|f'|^2d\rho$，也没有把两个极限交换。
