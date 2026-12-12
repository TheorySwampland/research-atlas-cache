# 内段非零时每一固定倍率高质量带都非指数小

Lacia，ising-05。接[短时质量截断 (1)–(4)](frequency.md)、[两片奇异值 (4)](rank.md)及其中的单切线候选输入。以下逐条切线，不作伸缩平均。$d\rho_0$ 是逆质量平方应力迹波的质量测度，$\rho_0([0,L])\le CL$ 且零点无原子。

## 谱上必要条件

若线段内段密度 $\Lambda_a$ 不恒为零，则对每个 $A>0$ 有有限 $C_{X,A}$，使每一枚偶 Schwartz 函数 $\chi$ 满足
$$
 \boxed{\quad
  |\chi(0)|^2\le C_{X,A}
       \int_0^\infty (1+m)|\chi(m)|^2 d\rho_0(m)
            \qquad(\operatorname{supp}\widehat\chi\subset[-A,A]).
 \quad}                                                             \tag{1}
$$
设 $H$ 是偶函数，$H(0)=1$，可写成任一紧支有限测度的 Fourier 变换，允许 $H=1$。则对每个 $\lambda>1$，
$$
       \boxed{\qquad
       \lim_{R\to\infty} \frac1R
             \log\int_{[R,\lambda R]} |H(m)|^2 d\rho_0(m)=0 .
        \qquad}                                                     \tag{2}
$$
零积分的对数按 $-\infty$ 处理。特别即使把有限多个等差点列上的全部原子去掉，任一固定倍率高质量带的余量仍满足同一结论，只要各列不包含零。确实可按正步长 $b$ 和首项 $a>0$，在 $a/b$ 非整数时乘 $\cos(2\pi m/b)-\cos(2\pi a/b)$，整数时乘 $\sin(\pi m/b)/(\pi m/b)$，再于零归一。取正半轴上的算术列即可。

若对每条实际切线可找出一组 $H,\lambda$ 及一列违反 (2) 的质量带，则按[内段选择](../../20261211-conformal-locality/light/selection.md)的其余候选输入得到完整 C。尚未证明原格有这类质量带。

## 任意长的质量余弦窗

[两片奇异值稿](rank.md)取三个分离矩形。令三矩形的直径、间隔都放大同一因子 $L$。按[内段解析密度 (1)](../../20261211-conformal-locality/light/single.md)，在任何给定大小的开构形内仍可取更小的三窗使内段读数非零。这里用到的是可在三个开矩形内分别取点、共线且内部比例留正余量的构形，$(r,\ell)$ 的像含非空开集。故存在中间紧支窗 $f$ 使 $w_D(f)\ne0$，$D$ 取原来放大后的左右两矩形之并。

以 $L$ 为长度单位，[短时截断 (3)](frequency.md)的可用半径有固定正下界，因其解析估计只需一组固定几何及归一的谱上盖。换回原单位，质量乘子的逆 Fourier 支撑半径允许到 $c L$。也可直接在原单位对同稿 (5) 的截断取宽度 $cL$，得相同半径。故选 $cL>A$ 后有
$$
   \chi(0) w_D(f)=-P_D\,\mathsf A\chi(M)\ell(f)
$$
对全部所示 $\chi$ 同时成立，$\mathsf A$ 为时间能量。这里用对 $\chi$ 的线性，允许零点值为零。右侧范数平方由谱给出的上盖为
$$
 \frac12\int\frac{d^2p}{(2\pi)^2}|\widehat f(p)|^2
      \int \sqrt{m^2+|p|^2}\,|\chi(m)|^2 d\rho_0(m)
        \le C_f\int(1+m)|\chi(m)|^2d\rho_0(m) .
$$
得到 (1)，常数不要求对 $A$ 一致。

令 $d\sigma=(1+m)d\rho_0$ 在整线偶对称分摊。由 (1) 和 Hilbert 空间表示，在给定 $A$ 下有偶 $h\in L^2(d\sigma)$，使
$$
                  \int\chi(m)h(m)\,d\sigma(m)=\chi(0)
$$
在该测试类成立。取一枚偶 Schwartz 函数 $H_0$，$H_0(0)=1$，逆 Fourier 支撑紧。把 $A$ 取得比 $H_0 H$ 逆 Fourier 支撑半径大二。对每个 $|u|<1$ 取 $\chi(m)=H_0(m)H(m)\cos(um)$，则有限复测度
$$
             d\nu(m)=H_0(m)H(m)h(m)\,d\sigma(m)
$$
在零点无原子，而 $\int e^{ium}d\nu(m)=1$ 于 $|u|<1$。它在 $R\le|m|\le\lambda R$ 的总变差至多
$$
       C\|h\|_{L^2(d\sigma)}
              \left(\int_{[R,\lambda R]} |H(m)|^2d\rho_0(m)\right)^{1/2}
$$
由 $H_0$ 的衰减即可。故只需下述一维引理。对数上极限非正已由 $H$ 有界和质量线性上盖给出。

## 一维引理

设有限复测度 $\mu$ 的 Fourier 变换 $F(u)=\int e^{ium}d\mu(m)$ 在 $(-1,1)$ 为零。若有固定 $\lambda>1,\delta>0$ 和趋于无穷的 $R$ 列，使
$$
         |\mu|\{R\le|m|\le\lambda R\}\le e^{-\delta R} ,
                                                                         \tag{3}
$$
则 $\mu=0$。应用于 $\mu=\nu-\delta_0$ 即得矛盾，证明 (2)。

可假定 $\|\mu\|\le1$，按需减少 $\delta$。置
$$
      F_R(z)=\int_{|m|<R}e^{izm}d\mu(m),\qquad
                |F_R(z)|\le e^{R|\Im z|} .
$$
假定 $F$ 已在 $(b-1,b)$ 为零。对 $0<d\le1/2$，给实点 $x=b-d$ 有
$$
                |F_R(x)|\le C e^{-c R d}                            \tag{4}
$$
当 $Rd$ 充分大。$c,C$ 只依赖 $\lambda,\delta$。为证此式，令 $c_0=(1+\lambda)/2$，$0<\eta<(\lambda-1)/2$，$n=\lfloor\eta R d\rfloor$，取
$$
         K_{R,d}(t)=\frac{\sin(c_0Rt)}{\pi t}
                           \left(\frac{\sin(t/d)}{t/d}\right)^n .
$$
其 Fourier 变换是 $[-c_0R,c_0R]$ 的指标与 $n$ 份 $[-1/d,1/d]$ 上均匀概率密度的卷积。因此介于零一之间，$|m|<R$ 为一，$|m|>\lambda R$ 为零。在 $|t|\ge d$ 上，$\left|\sin(t/d)/(t/d)\right|\le q<1$，保留两次幂作可积上盖，故核在该域的一次范数至多 $C q^{n-2}$。$F*K_{R,d}$ 在 $x$ 处只用此尾，和 $F_R(x)$ 的差至多 (3)，即得 (4)。

## 过端点

取小正 $\epsilon<1/16$。当 $R$ 沿所定列充分大时，(4) 同时给
$$
   \log|F_R(b-d)|\le -c R d/2\qquad (2\epsilon\le d\le1/2).
$$
在上、下半平面分别对 $e^{\pm iRz} F_R(z)$ 作 Poisson 上盖。函数在相应半平面内模至多一，故
$$
 \log |F_R(x+iy)|
   \le R|y|\left[1-\frac c{2\pi}
          \int_{2\epsilon}^{1/2}
              \frac{d\,{\rm d}d}{(b-d-x)^2+y^2}\right].
$$
这里只把实轴该段的严格负界保留，余处用零。可直接将负界作 Poisson 积分，按有界上方的次调和最大值原理比较，端点可先从内部光滑逼近。$|x+iy-b|\le\epsilon$ 时分母至多 $4d^2$。积分因而至少为 $\tfrac14\log(1/(4\epsilon))$。固定足够小的 $\epsilon=\epsilon(\lambda,\delta)$，使方括号至多 $-1$。

对 $|x-b|<\epsilon/2$ 的实点，取半径 $\epsilon/2$ 的圆周作 $\log|F_R|$ 次平均，得到
$$
                  |F_R(x)|\le e^{-R\epsilon/\pi}.
$$
实轴上 $F_R\to F$ 一致，于是零段延长了至少 $\epsilon/2$。迭代时保持同一 $R$ 列及相同增量，左右两个端点均可如此处理。最终 $F=0$ 于整线，测度为零。注意 (4) 在离端点 $d$ 处的指数正比于 $d$，此因子在 Poisson 积分中恰给对数发散。
